import json

input_file = "Electronics_5.json"
output_file = "electronics_small.inter"

count = 0

with open(input_file, 'r') as f, open(output_file, 'w') as out:
    # أول سطر (header)
    out.write("user_id:token\titem_id:token\trating:float\ttimestamp:float\n")
    
    for line in f:
        data = json.loads(line)
        
        user = data.get("reviewerID")
        item = data.get("asin")
        rating = data.get("overall")
        time = data.get("unixReviewTime")
        
        if user and item and rating and time:
            out.write(f"{user}\t{item}\t{rating}\t{time}\n")
            count += 1
        
        if count >= 5000:   # خدي 5000 فقط
            break

print("Done! Created electronics_small.inter")