from reference.aws_instances import instances


def test_instance_structure():
    assert isinstance(instances, list)


def test_instance_count():
    assert len(instances) >= 5


def test_instance_keys():
    sample = instances[0]
    assert "InstanceId" in sample
    assert "State" in sample