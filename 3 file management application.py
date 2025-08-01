import os

def create_file(filename):
    try:
        with open(filename, 'x') as f:
            print(f"file name {filename}: created successfully!")
    except FileExistError:
        print(F"file name{filename} already exists!")
    except Exception as E:
        print('an error occured!')

def view_all_files():
    files = os.listdir()
    if not files:
        print("No file found!")
    else:
        print("files in directoty!")
        for file in files:
            print(file)

def delete_file(filename):
    try:
        os.remove(filename)
        print(f'{filename} has been deleted successfully!')

    except  FileNotFoundError:
        print('File not found')

    except Exception as e:
        print('An error occured!')

def read_file(filename):
    try:
        with open('sample.txt', 'r') as f:
            content = f.read()
            print(f"Content of '{filename}' :\n{content}")

    except FileNotFoundError:
        print(f"{filename} does't exist! ")

    except Exception as e:
        print("An error occurred! ")

def edit_file(filename):
    try:
        with open("sample.txt" , 'a') as f:
            content = input('Enter data to add = ')
            f.write(content + "\n")
            print('content added to {filename} Successfully !')

    except FileNotFoundError:
        print(f"{filename} doesn't exist!")

    except Exception as e:
        print('An error occurred!')

def main():
    while True:
        print('File Management App')
        print('1: Create File')
        print('2: View all Files')
        print('3: Delete File')
        print('4: Read File')
        print('5: Edit File')
        print('6: Exit')

        choice = input("Enter your choice(1-6) =  ")
        
        if choice == '1':
            filename = input("Enter the file name to create = ")
            create_file(filename)
        
        elif choice == '2':
            view_all_files()

        elif choce == '3':
            filename = input("Enter the name of file you want to delete ")
            delete_files(filename)

        elif choice == '4':
            filename = input('Enter file name to read = ')
            read_file(filename)

        elif choice == '5':
            filename = input("Enter file name to edit = ")
            edit_file(filename)
        
        elif choice == '6':
            print("closing  the app ..........................")
            break
        
        else:
            print("In-valid syntax")

        if __name__ =="__main__":
            main()

     

       
