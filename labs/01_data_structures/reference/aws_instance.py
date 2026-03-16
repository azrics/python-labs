# Simulated AWS EC2 response

instances = [
    {
        "InstanceId": "i-101",
        "InstanceType": "t2.micro",
        "State": {"Name": "running"},
        "LaunchTime": "2024-01-10",
        "CPU": 1
    },
    {
        "InstanceId": "i-102",
        "InstanceType": "t2.medium",
        "State": {"Name": "stopped"},
        "LaunchTime": "2024-02-05",
        "CPU": 2
    },
    {
        "InstanceId": "i-103",
        "InstanceType": "t2.large",
        "State": {"Name": "running"},
        "LaunchTime": "2024-02-15",
        "CPU": 4
    },
    {
        "InstanceId": "i-104",
        "InstanceType": "t2.micro",
        "State": {"Name": "terminated"},
        "LaunchTime": "2024-03-01",
        "CPU": 1
    },
    {
        "InstanceId": "i-105",
        "InstanceType": "t2.small",
        "State": {"Name": "running"},
        "LaunchTime": "2024-03-10",
        "CPU": 1
    }
]