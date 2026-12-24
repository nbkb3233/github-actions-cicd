def validate_environment(environment: str) -> bool:
    return environment in {"dev", "test", "prod"}

def health_status() -> dict:
    return {"service": "deployment-demo", "status": "healthy"}

if __name__ == "__main__":
    print(health_status())
