system = {
    "name": "Payments Platform",
    "owner": {
        "team": "Core Infrastructure",
        "lead": "Maya",
    },
    "environment": "production",
    "services": [
        {
            "name": "payments-api",
            "status": "healthy",
        },
        {
            "name": "fraud-engine",
            "status": "degraded",
        },
        {
            "name": "ledger",
            "status": "healthy",
        },
    ],
}

def print_system_summary(system):
    print(f"System: {system["name"]}")
    print(f"Team: {system["owner"]["team"]}")
    print(f"Lead: {system["owner"]["lead"]}")
    print(f"Environment: {system["environment"]}")
    print(f"Services: {len(system["services"])}")
    print(f"Second service: {system["services"][1]["name"]}")
    print(f"Second service status: {system["services"][1]["status"]}")


print_system_summary(system)