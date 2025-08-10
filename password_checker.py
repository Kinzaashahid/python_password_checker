def check_password_strength(password):
    length = len(password)
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in "!@#$%^&*()-_=+[{]}\\|;:'\",<.>/?`~" for c in password)

    score = 0
    feedback = []

    # criteria 1: length
    if length >= 12:
        score += 1
    elif length >= 8:
        feedback.append("consider using longer password for better security.")

    # criteria 2: cases
    if has_lower and has_upper:
        score += 1
    else:
        feedback.append("Mixing uppercase and lowercase letters enhance security.")

    # criteria 3: digits
    if has_digit:
        score += 1
    else:
        feedback.append("including numbers adds to the complexity of password.")

    # criteria 4: special characters
    if has_special:
        score += 1
    else:
        feedback.append("special characters provides an extra layer of security.")

    
    if score >= 3:
        return "STRONG PASSWORD! KEEP IT WELL."
    else:
        return "WEAK PASSWORD." + " " .join(feedback)
    


if __name__ ==  "__main__":
    print("WELCOME TO THE PASSWORD STRENGHT CHECKER..!")
    print("type your password below (or type 'exit' to quit):")

    while True:
        password = input("> ")
        if not password:
            print("ENTER YOUR PASSWORD...")
            continue
            

        if password.lower() == 'exit':
            print("EXITING... STAY SECURE!")
            break
        
        strength_feedback = check_password_strength(password)
        print(strength_feedback)
        