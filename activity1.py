age = int(input("Enter your age: "))
can_swim = input("Can u swim 25metres? (yes/no) ")
adult_here = input("Is an adult here with you? (yes/no) ")

print()
print("========Entry Decision=========")
print("-" * 32)

# Age group check
if age < 4:
    print("Age group: Toddler")
elif age < 12:
    print("Age group: Child")
elif age < 18:
    print("Age group: Teen")
else:
    print("Age group: Adult")

# Pool area check (Deep pool vs Shallow end)
if age >= 12 and can_swim == "yes":
    print("Pool access: You may use the deep pool and the shallow end.")
elif can_swim == "yes" or adult_here == "yes":
    print("Pool access: You may use the shallow end only.")
else:
    print("Pool access: You cannot enter the pool without an adult.")

# Lifeguard reminder check
if not (adult_here == "yes"):
    print("Lifeguard reminder: No adult is with you—please check in with the lifeguard!")