#Write a python program to detect spam emails usinng predefined keywords
key = ["spam","welcome","trust us","can we meet","bonus","lottery"]
email = input("Write your mail here:")
if any(keyword in email.lower() for keyword in key):
    print("Spam mail")
else:
    print("Legitimate mail")
