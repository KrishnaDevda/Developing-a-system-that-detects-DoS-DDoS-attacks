from entropy import calculate_entropy
from model import DoSModel
from logger import secure_log

# Sample traffic data (IP list)
traffic = [
    "1.1.1.1", "1.1.1.1", "1.1.1.1",
    "2.2.2.2", "3.3.3.3"
]

packet_count = len(traffic)

# Step 1: Entropy
entropy = calculate_entropy(traffic)

# Step 2: ML Model
model = DoSModel()
model.train()

result = model.predict(packet_count, entropy)

print("Traffic Type:", result)

# Step 3: Secure Logging
secure_log(f"Packets={packet_count}, Entropy={entropy}, Result={result}")