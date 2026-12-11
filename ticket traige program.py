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
