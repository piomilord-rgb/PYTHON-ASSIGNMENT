sandwich_orders=['tuna sandwich','bacon sandwich','pastrani','pastrani','pastrani']
finished_sandwiches=[]
print("sorry the deli has run out of pastrami")
while 'pastrami' in sandwich_orders:
    sandwich_orders.remove('pastrami')
    while sandwich_orders:
        sandwich=sandwich_orders.pop()
        print(f"I made your {sandwich} sandwich")
        finished_sandwiches.append(sandwich)
        print("finished sandwich:")
        for sandwich in finished_sandwiches:
            print(sandwich)