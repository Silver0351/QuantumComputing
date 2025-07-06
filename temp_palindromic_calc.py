def digital_root(n):
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

# Base sequence DR sum from our previous calculations
base_sum = 747  # This gives DR = 9

# Palindromic bookend section
palindromic_base = [51, 1, 5, 1, 3, 1, 2, 7, 7, 2, 3, 6, 8, 1]
palindromic_base_dr = sum(digital_root(n) for n in palindromic_base)

print(f"Base sequence DR sum: {base_sum}")
print(f"Base DR: {digital_root(base_sum)}")
print(f"Palindromic base DR sum: {palindromic_base_dr}")

# Configuration A: Flutterbeat ending with 8/1/27
config_a_ending = palindromic_base + [8, 1, 27]
config_a_ending_dr = sum(digital_root(n) for n in config_a_ending)
config_a_total = base_sum + config_a_ending_dr
print(f"\nConfig A ending DR sum: {config_a_ending_dr}")
print(f"Config A total: {config_a_total}")
print(f"Config A overall DR: {digital_root(config_a_total)}")
print(f"Config A final DR: {digital_root(27)}")

# Configuration B: Palindromic ending with 1/8/27
config_b_ending = palindromic_base + [1, 8, 27]
config_b_ending_dr = sum(digital_root(n) for n in config_b_ending)
config_b_total = base_sum + config_b_ending_dr
print(f"\nConfig B ending DR sum: {config_b_ending_dr}")
print(f"Config B total: {config_b_total}")
print(f"Config B overall DR: {digital_root(config_b_total)}")
print(f"Config B final DR: {digital_root(27)}")

print(f"\nBoth achieve DR=9 overall: {digital_root(config_a_total) == 9 and digital_root(config_b_total) == 9}")
print(f"Both achieve DR=9 final: {digital_root(27) == 9}")
