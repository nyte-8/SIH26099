import unittest
from unittest.mock import patch

from app import app


class DemoAccessTests(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        self.client = app.test_client()

    @patch('matching.process_single_material')
    @patch('database.log_audit')
    def test_operator_can_run_demo_with_session_csrf_token(self, _log_audit, process_material):
        process_material.return_value = {
            'common_code': 'CNMC-TEST-001',
            'category': 'Pipe',
            'status': 'confirmed',
            'tolerance_score': 1.0,
            'standard_description': 'Steel pipe',
        }

        login = self.client.post('/login', json={'username': 'user', 'password': 'user'})
        self.assertEqual(login.status_code, 200)

        denied = self.client.post('/api/v1/load-sample-dataset', json={})
        self.assertEqual(denied.status_code, 403)

        current_user = self.client.get('/me').get_json()
        response = self.client.post(
            '/api/v1/load-sample-dataset',
            json={},
            headers={'X-CSRF-Token': current_user['csrf_token']},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()['total_ingested'], 12)
        self.assertEqual(process_material.call_count, 12)


if __name__ == '__main__':
    unittest.main()
