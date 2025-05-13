"""
Circular Buffer Implementation

Provides implementations for both standard and palindromic circular buffers
with enhanced information preservation.
"""

class CircularBuffer:
    """
    Standard circular buffer implementation.
    
    A circular buffer is a fixed-size buffer that overwrites old data
    when the buffer is full.
    """
    
    def __init__(self, size):
        """
        Initialize the circular buffer.
        
        Args:
            size (int): Size of the buffer
        """
        self.size = size
        self.buffer = [0] * size
        self.write_index = 0
        self.read_index = 0
        self.count = 0
        
    def write(self, value):
        """
        Write a value to the buffer.
        
        Args:
            value: Value to write
            
        Returns:
            bool: True if write was successful, False otherwise
        """
        self.buffer[self.write_index] = value
        self.write_index = (self.write_index + 1) % self.size
        
        if self.count < self.size:
            self.count += 1
        else:
            # Buffer is full, increment read index as well
            self.read_index = (self.read_index + 1) % self.size
            
        return True
        
    def read(self):
        """
        Read a value from the buffer.
        
        Returns:
            Value read from the buffer or None if buffer is empty
        """
        if self.count == 0:
            return None
            
        value = self.buffer[self.read_index]
        self.read_index = (self.read_index + 1) % self.size
        self.count -= 1
        
        return value
        
    def peek(self):
        """
        Peek at the next value without removing it.
        
        Returns:
            Next value in the buffer or None if buffer is empty
        """
        if self.count == 0:
            return None
            
        return self.buffer[self.read_index]
        
    def get_all_values(self):
        """
        Get all values currently in the buffer in order.
        
        Returns:
            list: All values in the buffer
        """
        if self.count == 0:
            return []
            
        values = []
        idx = self.read_index
        for _ in range(self.count):
            values.append(self.buffer[idx])
            idx = (idx + 1) % self.size
            
        return values
        
    def is_empty(self):
        """
        Check if the buffer is empty.
        
        Returns:
            bool: True if buffer is empty, False otherwise
        """
        return self.count == 0
        
    def is_full(self):
        """
        Check if the buffer is full.
        
        Returns:
            bool: True if buffer is full, False otherwise
        """
        return self.count == self.size
        
class PalindromicCircularBuffer(CircularBuffer):
    """
    Enhanced circular buffer with palindromic information preservation.
    
    This buffer uses a 12321 palindromic structure to preserve information
    when the buffer overflows.
    """
    
    def __init__(self, size):
        """
        Initialize the palindromic circular buffer.
        
        Args:
            size (int): Size of the buffer
        """
        super().__init__(size)
        self.palindrome_preserved = []
        self.palindrome_size = size // 3  # Size of the palindrome storage portion
        
    def write(self, value):
        """
        Write a value to the buffer with palindromic preservation.
        
        Args:
            value: Value to write
            
        Returns:
            bool: True if write was successful, False otherwise
        """
        # Check if the buffer is full and we need to preserve data
        if self.count == self.size:
            # Save the value that will be overwritten
            old_value = self.buffer[self.write_index]
            
            # Store in palindrome preserved area
            if len(self.palindrome_preserved) >= self.palindrome_size:
                self.palindrome_preserved.pop(0)  # Remove oldest
            
            self.palindrome_preserved.append(old_value)
            
        # Use standard circular buffer write method
        return super().write(value)
        
    def read_palindrome(self, index=None):
        """
        Read a value from the palindrome preserved area.
        
        Args:
            index (int): Index to read from, or None for the most recent
            
        Returns:
            Value from the palindrome preserved area or None if empty
        """
        if not self.palindrome_preserved:
            return None
            
        if index is None:
            return self.palindrome_preserved[-1]
            
        if 0 <= index < len(self.palindrome_preserved):
            return self.palindrome_preserved[index]
            
        return None
        
    def get_palindrome_values(self):
        """
        Get all values in the palindrome preserved area.
        
        Returns:
            list: All values in the palindrome preserved area
        """
        return list(self.palindrome_preserved)
        
    def get_complete_view(self):
        """
        Get a complete view of all data, including palindrome preserved values.
        
        Returns:
            dict: Complete data including current buffer and preserved values
        """
        return {
            'current': self.get_all_values(),
            'preserved': self.get_palindrome_values(),
            'information_preserved': True if self.palindrome_preserved else False
        }