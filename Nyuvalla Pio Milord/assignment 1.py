sandwich_orders=['tuna sandwich','bacon sandwich','egg sandwich']
finished_sandwiches=[]
while sandwich_orders:
    sandwich=sandwich_orders.pop()
    print(f"I made your {sandwich} sandwich")
    finished_sandwiches.append(sandwich)
    print("\nfinished_sandwiches:",finished_sandwiches)
