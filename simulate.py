import asyncio
import random
import httpx
import time

BASE_URL = "http://127.0.0.1:8000/api/v1"

# 📍 Hub coordinate targets for Bhubaneswar locations
HUBS = {
    "vani_vihar": (20.2961, 85.8245),
    "khandagiri": (20.2580, 85.7860),
    "patia": (20.3530, 85.8140)
}

async def simulate_driver(client, driver_id, lat, lng):
    # Cluster some drivers around the locations
    d_lat = lat + random.uniform(-0.005, 0.005)
    d_lng = lng + random.uniform(-0.005, 0.005)
    payload = {
        "driver_id": f"driver_{driver_id}",
        "latitude": d_lat,
        "longitude": d_lng
    }
    await client.post(f"{BASE_URL}/drivers/location", json=payload)

async def simulate_rider_quote(client, rider_id, hub_name, base_lat, base_lng):
    # Drop searches inside designated neighborhoods
    p_lat = base_lat + random.uniform(-0.002, 0.002)
    p_lng = base_lng + random.uniform(-0.002, 0.002)
    d_lat = base_lat + random.uniform(0.03, 0.06)
    d_lng = base_lng + random.uniform(0.03, 0.06)

    payload = {
        "rider_id": f"rider_{hub_name}_{rider_id}",
        "pickup_latitude": p_lat,
        "pickup_longitude": p_lng,
        "dropoff_latitude": d_lat,
        "dropoff_longitude": d_lng
    }
    try:
        response = await client.post(f"{BASE_URL}/rides/quote", json=payload)
        if response.status_code == 200:
            data = response.json()
            if random.random() > 0.3:
                booking_payload = {
                    "rider_id": data["rider_id"],
                    "zone_id": data["zone_id"],
                    "place_name": data["place_name"],  # Pass location text down
                    "distance_km": data["distance_km"],
                    "demand_count": data["market_conditions"]["demand_requests"],
                    "supply_count": data["market_conditions"]["available_drivers"],
                    "surge_multiplier": data["pricing"]["surge_multiplier"],
                    "total_fare": data["pricing"]["total_fare"]
                }
                await client.post(f"{BASE_URL}/rides/book", json=booking_payload)
    except Exception:
        pass

async def main():
    async with httpx.AsyncClient(limits=httpx.Limits(max_connections=200)) as client:
        print("🚀 Seeding sparse active drivers across hubs...")
        # Drop 1 driver in each area to create high demand constraint shortages
        await simulate_driver(client, "v1", *HUBS["vani_vihar"])
        await simulate_driver(client, "k1", *HUBS["khandagiri"])
        await simulate_driver(client, "p1", *HUBS["patia"])

        print("🔥 Ingesting concurrent surge queries for Vani Vihar, Khandagiri, & Patia...")
        tasks = []
        
        # Spawn traffic spikes across neighborhoods
        for i in range(40):
            tasks.append(simulate_rider_quote(client, i, "VaniVihar", *HUBS["vani_vihar"]))
        for i in range(30):
            tasks.append(simulate_rider_quote(client, i, "Khandagiri", *HUBS["khandagiri"]))
        for i in range(30):
            tasks.append(simulate_rider_quote(client, i, "Patia", *HUBS["patia"]))
            
        await asyncio.gather(*tasks)
        print("✅ Simulation cycle finished.")

if __name__ == "__main__":
    asyncio.run(main())