class ToDoList:
    def __init__(self):
        self.filename = "items.txt"
        self.items = []
        with open(self.filename, "a"):
            pass
        self.update_list()
    
    def run(self):
        answer = self.get_input()
        while answer.strip().lower() != "quit":
            
            if answer.strip().lower() == "add":
                self.add_item()
            elif answer.strip().lower() == "list":
                self.list_item( )
            elif answer.strip().lower() == "delete":
                self.delete_item()
            else:
                print("Invalid input: add, list, quit are the only valid input try again")
            answer = self.get_input()
          
    
    def get_input(self):
        answer = input("Do you want to add, list, delete or quit: ")
        return answer
    
    def add_item(self):
        item = input("Enter the item: ")
        
        with open(self.filename, "a") as f:
            f.write(item + "\n")
        self.update_list()

    def list_item(self):
        for index, item in enumerate(self.items,start = 1):
            print(str(index) + ". " + item)

    def delete_item(self):
        while True:
            number_input = input("Enter the item number: ")
            try:
                item_number = int(number_input)
                if (item_number) < 1 or (item_number) > len(self.items):
                    print("Invalid input")
                    continue
                else:
                    del self.items[(item_number) - 1]
                    self.update_file()
                    break
            except (ValueError)as e:
                    print(f"Invalid input! ({type(e).__name__}) Must be an integer and a valid item number: ")
                    continue

    def update_list(self):
        with open (self.filename, "r") as f:
            self.items = [item.rstrip() for item in f]

    def update_file(self):
        with open (self.filename, "w") as f:
            for item in self.items:
                f.write(f"{item}\n")

if __name__ == "__main__":
    shopping = ToDoList()
    shopping.run()