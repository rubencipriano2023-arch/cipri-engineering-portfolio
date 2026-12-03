from fastapi.testclient import TestClient
from app.main import app, _tasks

client = TestClient(app)

def setup_function():
    _tasks.clear()

def test_health():
    assert client.get('/health').json()['status'] == 'ok'

def test_task_lifecycle():
    created = client.post('/api/v1/tasks', json={'title': 'Ship MVP'} )
    assert created.status_code == 201
    task_id = created.json()['id']
    assert client.get(f'/api/v1/tasks/{task_id}').status_code == 200
    changed = client.patch(f'/api/v1/tasks/{task_id}', json={'status': 'done'})
    assert changed.json()['status'] == 'done'
    assert client.delete(f'/api/v1/tasks/{task_id}').status_code == 204
    assert client.get(f'/api/v1/tasks/{task_id}').status_code == 404

def test_validation():
    assert client.post('/api/v1/tasks', json={'title': ''}).status_code == 422
