email=input("Enter your Email : ")
k,j,d=0,0,0
if len(email)>=6: #1
    if email[0].isalpha(): #2
        if ("@" in email) and (email.count("@")==1): #3
            if (email[-4]==".") ^ (email[-3]=="."): #4
                for i in email:
                    if i==i.isspace(): #5
                        k=1
                    elif i.isalpha():
                        if i==i.upper(): #5
                            j=1
                    elif i.isdigit():
                        continue
                    elif i=="_" or i=="." or i=="@":
                        continue
                    else: #5
                        d=1
                    
                if k==1 or j==1 or d==1:
                    print("Wrong email 5 ")
                else:
                    print("valid email ")
                
                
            else:
                print("Wrong Email 4 ")
        else:
            print("Wrong Email 3")
        
    else:
        print("Wrong email 2 ")
        
else:
    print("Wrong Email 1 ")
    
    
    
    
    ## import re
#
#def is_valid_email(email):
 #   """
 #   Validate the email address using a regular expression.
#
 #   Args:
 #       email (str): The email address to validate.
#
 #   Returns:
 #       bool: True if the email is valid, False otherwise.
 #   """
 #   # Regular expression for validating an Email
 #   email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
 #   
 #   # Check if the email matches the regex pattern
 #   if re.match(email_regex, email):
 #       return True
 #   else:
 #       return False
#
#def main():
 #   """
 #   Main function to test email validation.
 #   """
 #   print("Email Validator")
 #   print("Please enter an email address to validate:")
 #   
 #   email = input("Email: ").strip()  # Get email input from user and remove any leading/trailing whitespace
#
 #   if is_valid_email(email):
 #       print("The email address is valid!")
 #   else:
 #       print("The email address is invalid. Please check the format and try again.")
#
#def __name__ == "__main__":
 #   main()  
#