class todo:
    def __init__(self):
        self.task = []
    def td(self):
        while(True):
            print(" 1.add task \n 2.see task \n 3.delet task")
            print("Choose the number what you want to do ")
            n = int(input())
            if n == 1:
                self.add()
                print("Task Added : ")
                continue
            elif n == 2:
                self.printtask()
                print(" ")
                continue
            elif n == 3:
                print(self.delete()," -> task deleted")
                continue
            else:
                break

    def add(self):        
        tasks = input("Enter tasks separated by space: ").split()
        self.task.extend(tasks)
        return
    def printtask(self):
        for i in range(len(self.task)):
            print(i+1,':',self.task[i] )
    def delete(self):
        index = int(input("enter the task number you want to delete : "))
        
        return self.task.pop(index-1)
obj = todo()
obj.td()