services = ["nginx", "mysql", "redis"]

print(services[0])
print(len(services))
services.append("ssh")
print(len(services))
print(services)

for service in (services):
    print(f"Service: {service}")
