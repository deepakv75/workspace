
from email import message

msg=message.EmailMessage()
msg.set_content("\ncoming here 1")
msg.set_content("\ncoming here 2")
msg.set_content("\ncoming here 3")
msg.set_content("\ncoming here 4")
msg.set_content("\ncoming here 5")

print(msg.get_content())