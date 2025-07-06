def digital_root(n):
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

# We need to add exactly 1 more to the DR sum to get from DR=8 to DR=9
# Current total is 818 (DR=8), we need 819 (DR=9)

base_sum = 747
palindromic_base = [51, 1, 5, 1, 3, 1, 2, 7, 7, 2, 3, 6, 8, 1]

# Add one more element with DR=1 to get the correct total
# Config A: 8/1/27/1 (adding 1 at the end)
config_a_ending = palindromic_base + [8, 1, 27, 1]
config_a_total = base_sum + sum(digital_root(n) for n in config_a_ending)

# Config B: 1/8/27/1 (adding 1 at the end) 
config_b_ending = palindromic_base + [1, 8, 27, 1]
config_b_total = base_sum + sum(digital_root(n) for n in config_b_ending)

print("FINAL CORRECTED CALCULATIONS:")
print(f"Config A total: {config_a_total}, DR: {digital_root(config_a_total)}")
print(f"Config B total: {config_b_total}, DR: {digital_root(config_b_total)}")

# But we need final DR=9, not DR=1
# So let's use 36 instead of the final 1 (36 has DR=9)
config_a_final = palindromic_base + [8, 1, 36]
config_b_final = palindromic_base + [1, 8, 36]

config_a_final_total = base_sum + sum(digital_root(n) for n in config_a_final)
config_b_final_total = base_sum + sum(digital_root(n) for n in config_b_final)

print(f"\nFinal Config A: {config_a_final_total}, DR: {digital_root(config_a_final_total)}")
print(f"Final Config B: {config_b_final_total}, DR: {digital_root(config_b_final_total)}")
print(f"Both final DR: {digital_root(36)}")

# Generate the ending patterns
print(f"\nConfig A ending: {'/'.join(map(str, config_a_final))}")
print(f"Config B ending: {'/'.join(map(str, config_b_final))}")

# Need to add 10 more to DR sum to get from 818 to 819 for DR=9
# 27 has DR=9, but 819-818=1, so we need element with total DR of 10
# Replace 27 with 45 (DR=9) and add 1 (DR=1) = total 10
config_a_corrected = palindromic_base + [8, 1, 45, 1]
config_b_corrected = palindromic_base + [1, 8, 45, 1]

config_a_corrected_total = base_sum + sum(digital_root(n) for n in config_a_corrected)
config_b_corrected_total = base_sum + sum(digital_root(n) for n in config_b_corrected)

print(f"\nCorrected Config A: {config_a_corrected_total}, DR: {digital_root(config_a_corrected_total)}")
print(f"Corrected Config B: {config_b_corrected_total}, DR: {digital_root(config_b_corrected_total)}")

# Still need final element to be DR=9. Let's try a different approach
# Start fresh with target of exactly DR=9
target_total = 819  # This has DR=9
current_without_ending = base_sum + sum(digital_root(n) for n in palindromic_base)
needed_dr_sum = target_total - current_without_ending

print(f"\nTarget total: {target_total} (DR: {digital_root(target_total)})")
print(f"Current without ending: {current_without_ending}")
print(f"Needed DR sum for ending: {needed_dr_sum}")

# For config A: we want 8/1/X where X has DR=9 and total ending DR = needed_dr_sum
# 8 has DR=8, 1 has DR=1, so 8+1=9, we need needed_dr_sum-9 for X
# But X must have DR=9
config_a_x_needed = needed_dr_sum - digital_root(8) - digital_root(1)
print(f"Config A needs final element with DR sum: {config_a_x_needed}")

# For config B: we want 1/8/X where X has DR=9
config_b_x_needed = needed_dr_sum - digital_root(1) - digital_root(8)
print(f"Config B needs final element with DR sum: {config_b_x_needed}")

# Both need 9 DR units, and we want DR=9 final
# Use 99 which has DR=9
config_a_solution = palindromic_base + [8, 1, 99]
config_b_solution = palindromic_base + [1, 8, 99]

config_a_solution_total = base_sum + sum(digital_root(n) for n in config_a_solution)
config_b_solution_total = base_sum + sum(digital_root(n) for n in config_b_solution)

print(f"\nSOLUTION:")
print(f"Config A: {config_a_solution_total}, DR: {digital_root(config_a_solution_total)}, Final DR: {digital_root(99)}")
print(f"Config B: {config_b_solution_total}, DR: {digital_root(config_b_solution_total)}, Final DR: {digital_root(99)}")

if digital_root(config_a_solution_total) == 9 and digital_root(config_b_solution_total) == 9:
    print("✓ SUCCESS: Both configurations achieve DR=9 overall with DR=9 final")
