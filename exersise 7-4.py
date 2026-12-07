# processing a queue of pending system updates
unverified_users = ['alice', 'brain', 'candice']
confirmed_users = []

#process each user until the unverified list is empty
while unverified_users:
    current_user = unverified_users.pop()

    print(f"Verifying user:{current_user.title()}")
    confirmed_users.append(current_user)
    # Display all processed users 
    print("\nThe following users have been verified:")
    for confirmed_user in confirmed_users:
        print(f"-{confirmed_user.title()}")
