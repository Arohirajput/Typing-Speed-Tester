import time

print("==== TYPE SPEED TESTER ====")

sentence = "Python is an interesting programming language"
print("\nType this sentence:")
print(sentence)

input("\nPress Enter when you are ready...")
start_time = time.time()
typed_text = input("\nstart typing: ")

end_time = time.time()

time_taken = end_time - start_time

# Calculate words per minute
words = len(typed_text.split())
minutes = time_taken / 60

if minutes > 0:
   speed = words / minutes
else:
  speed = 0

# Calculate accuracy
correct = 0

for i in range(min(len(sentence),len(typed_text))):
  if sentence[i] == typed_text[i]:
    correct += 1

accuracy = (correct / len(sentence))*100

print("\n==== YOUR RESULT ====")
print("Time Taken:", round(time_taken,2),"seconds")
print("Typing Speed:", round(speed,2),"WPM")
print("Accuracy:", round(accuracy , 2), "%")
 
 
