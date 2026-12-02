server_name = "web-01"
total_disk = 200
used_disk = 80
free_disk = total_disk - used_disk
percent_used = used_disk / total_disk * 100
message = f"Server {server_name} has {free_disk} GB free ({percent_used}% used)"
print(message)
