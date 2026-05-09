#!/usr/bin/env python3

import csv
import random
import math
import os
from datetime import datetime, timedelta

def main():
    random.seed(20260509)
    base_dir = "/Users/suleyman/Projects/DCPRJCT/ToolSites/Datasets/csv-datasets"
    
    stats = []

    def ensure_dir(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)

    def write_summary(path, rows):
        size = os.path.getsize(path)
        stats.append(f"{path}: {rows} rows, {size} bytes")

    # 1. Wine Quality Red
    wine_path = os.path.join(base_dir, "classic/wine-quality-red-1599.csv")
    ensure_dir(wine_path)
    wine_headers = ["fixed acidity", "volatile acidity", "citric acid", "residual sugar", "chlorides", "free sulfur dioxide", "total sulfur dioxide", "density", "pH", "sulphates", "alcohol", "quality"]
    with open(wine_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f, delimiter=';', quoting=csv.QUOTE_MINIMAL)
        writer.writerow(wine_headers)
        for _ in range(1599):
            row = [
                round(random.gauss(8.3, 1.7), 1),       # fixed acidity
                round(random.gauss(0.52, 0.17), 2),    # volatile acidity
                round(max(0, random.gauss(0.27, 0.19)), 2), # citric acid
                round(random.gauss(2.5, 1.4), 1),      # residual sugar
                round(random.gauss(0.087, 0.047), 3),  # chlorides
                round(max(1, random.gauss(15.8, 10.4))), # free sulfur dioxide
                round(max(6, random.gauss(46.4, 32.8))), # total sulfur dioxide
                round(random.gauss(0.9967, 0.0018), 5), # density
                round(random.gauss(3.31, 0.15), 2),    # pH
                round(random.gauss(0.65, 0.16), 2),    # sulphates
                round(random.gauss(10.4, 1.1), 1),     # alcohol
                random.randint(3, 8)                   # quality
            ]
            writer.writerow(row)
    write_summary(wine_path, 1599)

    # 2. Titanic
    titanic_path = os.path.join(base_dir, "classic/titanic-891.csv")
    ensure_dir(titanic_path)
    titanic_headers = ["PassengerId", "Survived", "Pclass", "Name", "Sex", "Age", "SibSp", "Parch", "Ticket", "Fare", "Cabin", "Embarked"]
    surnames = ["Braund", "Cumings", "Heikkinen", "Futrelle", "Allen", "Moran", "McCarthy", "Palsson", "Johnson", "Nasser"]
    first_names = ["Owen Harris", "John Bradley", "Laina", "Jacques Heath", "William Henry", "James", "Timothy J", "Gosta Leonard", "Elisabeth Vilhelmina", "Nicholas"]
    with open(titanic_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f, quoting=csv.QUOTE_MINIMAL)
        writer.writerow(titanic_headers)
        for i in range(1, 892):
            pclass = random.choices([1, 2, 3], weights=[0.24, 0.21, 0.55])[0]
            sex = random.choice(["male", "female"])
            
            # Correlation: survival
            survive_prob = 0.1
            if sex == "female": survive_prob += 0.5
            if pclass == 1: survive_prob += 0.2
            if pclass == 2: survive_prob += 0.1
            survived = 1 if random.random() < survive_prob else 0
            
            name = f"{random.choice(surnames)}, {random.choice(first_names)}"
            age = round(random.uniform(0.4, 80), 1) if random.random() > 0.2 else ""
            sibsp = random.randint(0, 8) if random.random() < 0.1 else random.randint(0, 2)
            parch = random.randint(0, 6) if random.random() < 0.1 else random.randint(0, 2)
            ticket = f"{random.randint(10000, 999999)}"
            fare = round(random.expovariate(1/32), 4)
            cabin = f"{random.choice('ABCDEF')}{random.randint(1, 150)}" if random.random() < 0.23 else ""
            embarked = random.choices(["S", "C", "Q"], weights=[0.72, 0.19, 0.09])[0] if random.random() > 0.002 else ""
            
            writer.writerow([i, survived, pclass, name, sex, age, sibsp, parch, ticket, fare, cabin, embarked])
    write_summary(titanic_path, 891)

    # 3. OHLCV AAPL
    ohlcv_path = os.path.join(base_dir, "tabular/ohlcv-aapl-daily-2520.csv")
    ensure_dir(ohlcv_path)
    ohlcv_headers = ["date", "open", "high", "low", "close", "adj_close", "volume"]
    with open(ohlcv_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(ohlcv_headers)
        curr_price = 50.0
        curr_date = datetime(2016, 1, 4)
        drift = 0.0003
        sigma = 0.018
        rows_written = 0
        while rows_written < 2520:
            if curr_date.weekday() < 5:  # Mon-Fri
                open_p = curr_price
                # GBM for close
                shock = random.gauss(0, 1)
                curr_price = curr_price * math.exp((drift - 0.5 * sigma**2) + sigma * shock)
                close_p = curr_price
                
                high_p = max(open_p, close_p) * (1 + abs(random.gauss(0, 0.005)))
                low_p = min(open_p, close_p) * (1 - abs(random.gauss(0, 0.005)))
                adj_close = close_p * 0.95 # Simplified
                volume = int(random.uniform(50_000_000, 200_000_000))
                
                writer.writerow([curr_date.strftime("%Y-%m-%d"), round(open_p, 2), round(high_p, 2), round(low_p, 2), round(close_p, 2), round(adj_close, 2), volume])
                rows_written += 1
            curr_date += timedelta(days=1)
    write_summary(ohlcv_path, 2520)

    # 4. NYC Taxi
    taxi_path = os.path.join(base_dir, "tabular/nyc-taxi-trips-10k.csv")
    ensure_dir(taxi_path)
    taxi_headers = ["pickup_datetime", "dropoff_datetime", "passenger_count", "trip_distance", "pickup_lng", "pickup_lat", "dropoff_lng", "dropoff_lat", "fare_amount", "tip_amount", "total_amount", "payment_type"]
    
    def haversine(lon1, lat1, lon2, lat2):
        # returns distance in miles approx
        lon1, lat1, lon2, lat2 = map(math.radians, [lon1, lat1, lon2, lat2])
        dlon = lon2 - lon1
        dlat = lat2 - lat1
        a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
        c = 2 * math.asin(math.sqrt(a))
        return c * 3956

    with open(taxi_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(taxi_headers)
        start_ts = datetime(2023, 1, 1)
        for _ in range(10000):
            p_lng = random.uniform(-74.05, -73.75)
            p_lat = random.uniform(40.63, 40.89)
            d_lng = random.uniform(-74.05, -73.75)
            d_lat = random.uniform(40.63, 40.89)
            
            dist_direct = haversine(p_lng, p_lat, d_lng, d_lat)
            trip_distance = round(dist_direct * 1.3 + random.uniform(0, 0.5), 2)
            
            pickup_dt = start_ts + timedelta(seconds=random.randint(0, 31536000))
            duration = timedelta(minutes=trip_distance * 2 + random.uniform(2, 10))
            dropoff_dt = pickup_dt + duration
            
            passengers = random.choices([1, 2, 3, 5, 6], weights=[0.7, 0.1, 0.05, 0.1, 0.05])[0]
            
            # Fare: $2.50 base + $2.50 per mile approx
            fare = 2.50 + trip_distance * 2.50
            if pickup_dt.hour >= 16 and pickup_dt.hour <= 20: fare += 1.0 # Surge
            fare = round(fare, 2)
            
            pay_type = random.choices(["credit_card", "cash", "no_charge", "dispute"], weights=[0.75, 0.23, 0.01, 0.01])[0]
            tip = round(fare * 0.18, 2) if pay_type == "credit_card" else 0.0
            total = round(fare + tip + 0.5, 2) # 0.5 tax/mta
            
            writer.writerow([
                pickup_dt.strftime("%Y-%m-%d %H:%M:%S"),
                dropoff_dt.strftime("%Y-%m-%d %H:%M:%S"),
                passengers, trip_distance, 
                round(p_lng, 6), round(p_lat, 6), round(d_lng, 6), round(d_lat, 6),
                fare, tip, total, pay_type
            ])
    write_summary(taxi_path, 10000)

    # 5. Server Metrics
    server_path = os.path.join(base_dir, "tabular/server-metrics-50k.csv")
    ensure_dir(server_path)
    server_headers = ["timestamp", "host", "region", "cpu_pct", "mem_pct", "disk_io_kbps", "net_in_kbps", "net_out_kbps", "errors_per_min"]
    regions = ["us-east-1", "us-west-2", "eu-west-1", "ap-south-1", "sa-east-1"]
    hosts = [f"host-{i:02d}" for i in range(20)]
    host_region_map = {h: random.choice(regions) for h in hosts}
    
    with open(server_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(server_headers)
        base_time = datetime(2024, 5, 1, 12, 0, 0)
        # 50,000 rows / 20 hosts = 2500 timestamps
        for t in range(2500):
            ts = (base_time + timedelta(seconds=t)).strftime("%Y-%m-%dT%H:%M:%SZ")
            for h in hosts:
                cpu = random.gauss(20, 10)
                if random.random() < 0.02: cpu = random.uniform(80, 98) # Spike
                cpu = round(max(1, min(100, cpu)), 1)
                
                mem = round(random.uniform(30, 70), 1)
                disk = round(random.expovariate(1/500), 1)
                net_in = round(random.expovariate(1/1000), 1)
                net_out = round(random.expovariate(1/2000), 1)
                errors = 0 if random.random() > 0.05 else random.randint(1, 5)
                
                writer.writerow([ts, h, host_region_map[h], cpu, mem, disk, net_in, net_out, errors])
    write_summary(server_path, 50000)

    # Final Summary
    for s in stats:
        print(s)

if __name__ == "__main__":
    main()
