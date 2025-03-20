#!/bin/bash
# LilyGo ESP32 S3 Benchmark File Uploader
# This script helps prepare SD cards for the benchmark system

# Terminal colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[0;33m'
NC='\033[0m' # No Color

# Print header
echo -e "${GREEN}=== LilyGo ESP32 S3 Benchmark File Uploader ===${NC}"
echo "This script will help prepare an SD card for the tonal compression benchmark."
echo 

# Check if benchmark files exist
if [ ! -f benchmark_data.bin ] || [ ! -f large_test.bin ]; then
    echo -e "${YELLOW}Benchmark files not found in current directory.${NC}"
    echo "Attempting to generate them using the Python script..."
    
    if command -v python3 > /dev/null; then
        python3 generate_benchmark_data.py
    elif command -v python > /dev/null; then
        python generate_benchmark_data.py
    else
        echo -e "${RED}Error: Python not found. Please install Python or manually create the benchmark files.${NC}"
        exit 1
    fi
    
    if [ ! -f benchmark_data.bin ] || [ ! -f large_test.bin ]; then
        echo -e "${RED}Failed to generate benchmark files. Exiting.${NC}"
        exit 1
    fi
fi

# Find available SD card devices
echo -e "${YELLOW}Looking for storage devices...${NC}"

if [[ "$OSTYPE" == "darwin"* ]]; then
    # macOS
    echo "Detected macOS system"
    DEVICES=$(diskutil list | grep -E 'external' | grep -v 'disk0' | awk '{print $1}')
    if [ -z "$DEVICES" ]; then
        echo -e "${RED}No external storage devices found.${NC}"
        echo "Please insert an SD card and try again."
        exit 1
    fi
    
    # Display available devices
    echo -e "${GREEN}Found the following storage devices:${NC}"
    COUNT=1
    declare -a DEVICE_ARRAY
    
    for dev in $DEVICES; do
        echo "$COUNT) $dev"
        DEVICE_ARRAY[$COUNT]=$dev
        COUNT=$((COUNT+1))
    done
    
    # Ask user to select a device
    echo
    echo "Which device is your SD card? (enter number)"
    read -r selection
    
    if [[ ! "$selection" =~ ^[0-9]+$ ]] || [ "$selection" -lt 1 ] || [ "$selection" -ge "$COUNT" ]; then
        echo -e "${RED}Invalid selection. Exiting.${NC}"
        exit 1
    fi
    
    SELECTED_DEVICE=${DEVICE_ARRAY[$selection]}
    echo "Selected device: $SELECTED_DEVICE"
    
    # Ask for confirmation
    echo -e "${RED}WARNING: All data on $SELECTED_DEVICE will be erased!${NC}"
    echo "Are you sure you want to continue? (y/N)"
    read -r confirm
    
    if [[ ! "$confirm" =~ ^[Yy]$ ]]; then
        echo "Operation cancelled."
        exit 0
    fi
    
    # Format SD card
    echo -e "${YELLOW}Formatting SD card...${NC}"
    diskutil eraseDisk FAT32 BENCHMARK MBRFormat $SELECTED_DEVICE
    
    # Mount the SD card
    MOUNT_POINT="/Volumes/BENCHMARK"
    if [ ! -d "$MOUNT_POINT" ]; then
        echo -e "${RED}Failed to mount SD card. Please try manually.${NC}"
        exit 1
    fi
    
    # Copy benchmark files
    echo -e "${YELLOW}Copying benchmark files to SD card...${NC}"
    cp benchmark_data.bin "$MOUNT_POINT/"
    cp large_test.bin "$MOUNT_POINT/"
    
    # Unmount the SD card
    echo -e "${YELLOW}Unmounting SD card...${NC}"
    diskutil unmount "$MOUNT_POINT"
    
elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
    # Linux
    echo "Detected Linux system"
    DEVICES=$(lsblk -o NAME,SIZE,TYPE,MOUNTPOINT | grep -E 'sd[a-z]|mmcblk[0-9]' | grep -v 'part' | awk '{print $1}')
    
    if [ -z "$DEVICES" ]; then
        echo -e "${RED}No storage devices found.${NC}"
        echo "Please insert an SD card and try again."
        exit 1
    fi
    
    # Display available devices
    echo -e "${GREEN}Found the following storage devices:${NC}"
    COUNT=1
    declare -a DEVICE_ARRAY
    
    for dev in $DEVICES; do
        if [[ "$dev" == mmcblk* ]]; then
            dev_path="/dev/$dev"
            part_dev="${dev}p1"
        else
            dev_path="/dev/$dev"
            part_dev="${dev}1"
        fi
        
        echo "$COUNT) $dev_path ($(lsblk -o SIZE,MODEL -n -d $dev_path | tr -s ' '))"
        DEVICE_ARRAY[$COUNT]=$dev
        COUNT=$((COUNT+1))
    done
    
    # Ask user to select a device
    echo
    echo "Which device is your SD card? (enter number)"
    read -r selection
    
    if [[ ! "$selection" =~ ^[0-9]+$ ]] || [ "$selection" -lt 1 ] || [ "$selection" -ge "$COUNT" ]; then
        echo -e "${RED}Invalid selection. Exiting.${NC}"
        exit 1
    fi
    
    SELECTED_DEVICE=${DEVICE_ARRAY[$selection]}
    
    if [[ "$SELECTED_DEVICE" == mmcblk* ]]; then
        dev_path="/dev/$SELECTED_DEVICE"
        part_dev="/dev/${SELECTED_DEVICE}p1"
    else
        dev_path="/dev/$SELECTED_DEVICE"
        part_dev="/dev/${SELECTED_DEVICE}1"
    fi
    
    echo "Selected device: $dev_path"
    
    # Ask for confirmation
    echo -e "${RED}WARNING: All data on $dev_path will be erased!${NC}"
    echo "Are you sure you want to continue? (y/N)"
    read -r confirm
    
    if [[ ! "$confirm" =~ ^[Yy]$ ]]; then
        echo "Operation cancelled."
        exit 0
    fi
    
    # Format SD card
    echo -e "${YELLOW}Formatting SD card...${NC}"
    
    # Unmount if mounted
    mount_point=$(lsblk -o MOUNTPOINT -n $part_dev 2>/dev/null)
    if [ -n "$mount_point" ] && [ "$mount_point" != "" ]; then
        echo "Unmounting $part_dev from $mount_point..."
        sudo umount $part_dev
    fi
    
    # Create new partition table and FAT32 partition
    echo "Creating new partition table and FAT32 partition..."
    sudo parted $dev_path --script -- mklabel msdos
    sudo parted $dev_path --script -- mkpart primary fat32 1MiB 100%
    
    # Format FAT32
    echo "Formatting partition as FAT32..."
    sudo mkfs.vfat -F 32 -n "BENCHMARK" $part_dev
    
    # Mount the SD card
    mount_dir="/tmp/benchmark_sd"
    mkdir -p $mount_dir
    sudo mount $part_dev $mount_dir
    
    # Copy benchmark files
    echo -e "${YELLOW}Copying benchmark files to SD card...${NC}"
    sudo cp benchmark_data.bin $mount_dir/
    sudo cp large_test.bin $mount_dir/
    
    # Sync and unmount
    echo "Syncing data..."
    sync
    
    echo -e "${YELLOW}Unmounting SD card...${NC}"
    sudo umount $mount_dir
    rmdir $mount_dir
    
else
    # Windows/Other
    echo -e "${YELLOW}Automatic SD card formatting not available on this OS.${NC}"
    echo "Please manually format the SD card as FAT32 and copy the benchmark files to it."
    echo "Required files:"
    echo "- benchmark_data.bin"
    echo "- large_test.bin"
    exit 0
fi

echo 
echo -e "${GREEN}SD card preparation complete!${NC}"
echo "The SD card now contains the benchmark files and is ready to use."
echo "Next steps:"
echo "1. Insert the SD card into your LilyGo T-Dongle-S3 device"
echo "2. Upload the benchmark sketch to the device"
echo "3. Run the benchmark tests"
echo 
echo "For more information, refer to TONAL_BENCHMARK_README.md"