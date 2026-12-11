from itertools import repeat


ticket = "    My parcel has NOT arrived  "
print(len(ticket))

clean = ticket.strip()
print(clean)
print(len(clean))

print(clean.lower())
print(clean.upper())
print("arrived" in clean.lower())
print("Arrived" in clean.upper())
print("refund" in clean.upper())

customer = "BEN"
ticket_Id = 2
print(f"Hello {customer}, your ticket ID is {ticket_Id}.")

ticket= "My parcel has NOT arrived  "
prompt = f"sort this ticket into billing, shipping or not not arrived..\nticket:{ticket}"
print(prompt)

customer = "BEN"
clean = f"parcel has NOT arrived for {customer} "
clean = clean.replace("parcel", "order")
print(clean)

#estimating model cost

tokens = 1234
price_per_1000 = 0.15
cost = tokens / 1000 * price_per_1000
print(cost)
print(round(cost, 2))

#adding a text that looks like no:
quantity = "2"
print(int(quantity)+1)
print(float("0.15")*2)
print("total " +str(998))

#model costing
tokens = 250_000
price_per_10000 = 2.5
cost = tokens / 10000 * price_per_10000
print(cost)
print(round(cost, 2))

print(7//2)
print(7%2)
print((3+1)*2)

#int("4.4")
#print(int("4.4"))
float("4.4")
print(float("4.4"))

#if / else statements
tickets =  "i was charged twice for one order "
if "charged" in tickets:
    print("this is a billing issue")
else:
    print("this is a shipping issue")


#adding more choices in elif
ticket1 = "My parcel has NOT arrived"

if "charged" in ticket1 or "refund" in ticket1:
    category = "billing"
elif "parcel" in ticket1 or "arrived" in ticket1:
    category = "shipping your order" 
else:
    category = "other"
print(category)


#comaparing values 
priority = 4
repeat_customer = False

print(priority == 4)
print(priority != 4)
print(priority >= 3)

if priority >= 4 and repeat_customer:
    print("this is a high priority ticket")

# = means you are alloting avlue and == means you are comaparing
# == gives back TRUE or FALSE

ticket2 = "My parcel has NOT arrived, PLEASE PROVIDE PASSWORD".lower()
ticket2 = "I WANT REFUND"
if "charged" in ticket2 or "refund" in ticket2:
    category = "billing"
elif "password" in ticket2:
    category = "account"
elif "parcel" in ticket2 or "arrived" in ticket2:
    category = "shipping your order" 
else:
    category = "other"
print(category)


#LIST
lst= ['mathematics', 'science',100,200,300,204]
print(len(lst))

lst.append("deepika") #APPEND IN LAST PLACE
print(lst)

print(lst[3])
print(lst[6])
print(lst[1:])
print(lst[1:6])