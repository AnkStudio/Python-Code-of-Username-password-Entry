import os
import time
print("""Username/password Entry""")
print("""[1.] Continued With New Setup.
      [2.]I Allready have continued with it.  """)
setup =input("[?]:")
if setup == '1':
    name =input(str("Enter UserName:"))
    password =input(str("Enter Password:"))
    with open ('username.txt',"w") as f:
        f.writelines(name)
        with open ('password.txt',"w") as f:
            f.writelines(password)
            print("Setup Completed , Now you can go with Setup No [2.]")
            time.sleep(3)
            quit()
if setup == '2':
    login_pass= open('password.txt')
    login_username= open('username.txt')
    l1=login_pass.read()        
    l2=login_username.read()   
    while True:
        login=input(str("Enter the password for "+l2+":"))
        if login == l1:
            print("System Access Granted")
            quit()
        else:
            print("Wrong password!")
