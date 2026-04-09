name = input("Enter your name: ")
age = int(input("Enter your age: "))
marks = float(input("Enter your marks: "))

status = "Adult" if age >= 18 else "Minor"

if marks >= 90:
    grade = "A"
elif marks >= 75:
    grade = "B"
elif marks >= 50:
    grade = "C"
else:
    grade = "Fail"

print(/nName: {name}\nStatus: {status}\nGrade: {grade}")

count = 0
print("Numbers divisible by 3 between 1 and 30:")

for number in range(1, 31): 
    if number % 3 == 0:
        print(number, end=" ")
        count += 1

print(f"\nTotal count: {count}")
text = input("Enter a string: ").lower()


char_count = len(text)


vowels = "aeiou"
vowel_count = sum(1 for char in text if char in vowels)


is_palindrome = text == text[::-1]

print(f"Characters: {char_count}")
print(f"Vowels: {vowel_count}")
print(f"Is Palindrome: {is_palindrome}")
numbers = [12, 45, 2, 89, 33]

def analyze_list(data):
    largest = data[0]
    total = 0
    for num in data:
        if num > largest:
            largest = num
        total += num
    return largest, total

max_val, sum_val = analyze_list(numbers)
print(f"List: {numbers}")
print(f"Largest: {max_val}, Sum: {sum_val}")
# Create dictionary
student = {
    "name": "Alex",
    "age": 20,
    "marks": 85
}


student["marks"] = 92


student["grade"] = "A"


print("Student Details:")
for key, value in student.items():
    print(f"{key.capitalize()}: {value}")