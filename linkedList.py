# صنف العقدة
class Node:

	# دالة لتهيئة كائن العقدة
	def __init__(self, data):
		self.data = data # إسناد البيانات
		self.next = None # null تهيئة العقدة اللاحقة لتكون

	def push(self, new_data):
		new_node = Node(new_data)
		new_node.next = self.head
		self.head = new_node



	# صنف القائمة المترابطة الذي يحتوي على كائن عقدة
class LinkedList:

	# تهيئة رأس القائمة
	def __init__(self):
		self.head = None


    def printList(self):
        temp = self.head
        while (temp):
        print (temp.data)
        temp = temp.next


if __name__=='__main__':

	# نبدأ بقائمة مترابطة فارغة
	llist = LinkedList()

	llist.head = Node(1)
	second = Node(2)
	third = Node(3)

	list.head.next = second;

	second.next = third;

list.push(7);

list.printList()
    
