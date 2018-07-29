#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CashPy
Copyright 2018 Alexandre Martins (a.k.a Maral Afris). All rights reserved.
"""
import unittest
import json

from models.base import db
from models import BankModel
from repositories import BankRepository
from server import DatabaseServer


db_server = DatabaseServer().server


class TestBank(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.client = db_server.test_client()

    def setUp(self):
        db.create_all()

    def tearDown(self):
        db.session.remove()
        db.drop_all()

    def test_get(self):
        """ The GET on /banks with ID should return a bank """
        data1 = {'name': 'Test', 'icon': 'Nope', 'number': 'A01', 'id': 1}
        BankRepository.create(name=data1['name'], icon=data1['icon'],
                              number=data1['number'])
        response = self.client.get('/banks/{}'.format(data1['id']))

        self.assertEqual(response.status_code, 200)
        response_json = json.loads(response.data.decode('utf-8'))
        self.assertEqual(response_json, {'bank': [data1, {}]})

    def test_get_fail(self):
        """ The GET on /banks with invalid should not return a bank """
        response = self.client.get('/banks/1')
        self.assertEqual(response.status_code, 404)
        response_json = json.loads(response.data.decode('utf-8'))
        self.assertEqual(response_json,
                         {'message': 'Bank with ID 1 not found'})

    def test_get_all(self):
        """ The GET on /banks without ID should return all banks """
        data1 = {'name': 'Test', 'icon': 'Nope', 'number': 'A01', 'id': 1}
        data2 = {'name': 'Test', 'icon': 'None', 'number': 'A02', 'id': 2}
        BankRepository.create(name=data1['name'], icon=data1['icon'],
                              number=data1['number'])
        BankRepository.create(name=data2['name'], icon=data2['icon'],
                              number=data2['number'])
        response = self.client.get('/banks')

        self.assertEqual(response.status_code, 200)
        response_json = json.loads(response.data.decode('utf-8'))
        print(response_json)
        self.assertEqual(response_json, {'bank': [[data1, data2], {}]})

    def test_get_all_empty(self):
        """ The GET on /banks with empty bank data should return 404 """
        response = self.client.get('/banks')
        self.assertEqual(response.status_code, 404)
        response_json = json.loads(response.data.decode('utf-8'))
        self.assertEqual(response_json,
                         {'message': 'No banks found'})

    def test_create(self):
        """ The POST on /banks should create a bank """
        data1 = {'name': 'Test', 'icon': 'Nope', 'number': 'A01', 'id': 1}
        post_data = {i: data1[i] for i in data1 if i != 'id'}
        response = self.client.post(
            '/banks',
            content_type='application/json',
            data=json.dumps(post_data)
            )

        # Verify API return
        self.assertEqual(response.status_code, 201)
        response_json = json.loads(response.data.decode('utf-8'))
        self.assertEqual(response_json,
                         {'message': 'Created bank', 'bank': [data1, {}]})
        self.assertEqual(BankModel.query.count(), 1)

        # Verify database info
        bank = BankRepository.get(id=data1['id'])
        self.assertEqual(bank.name, data1['name'])
        self.assertEqual(bank.icon, data1['icon'])
        self.assertEqual(bank.number, data1['number'])

    def test_create_fail(self):
        """ The bad POST on /banks should NOT create a bank """
        post_data = {'plop': 'Test'}
        response = self.client.post(
            '/banks',
            content_type='application/json',
            data=json.dumps(post_data)
            )

        # Verify API return
        self.assertEqual(response.status_code, 400)

    def test_update(self):
        """ The PUT on /banks should update an bank's info """
        data1 = {'name': 'Test', 'icon': 'Nope', 'number': 'A01', 'id': 1}
        data2 = {'name': 'Test 2', 'icon': 'None', 'number': 'A02', 'id': 1}
        put_data = {i: data2[i] for i in data2 if i != 'id'}
        BankRepository.create(name=data1['name'], icon=data1['icon'],
                              number=data1['number'])
        response = self.client.put(
            '/banks/{}'.format(data2['id']),
            content_type='application/json',
            data=json.dumps(put_data)
        )

        # Verify API return
        self.assertEqual(response.status_code, 200)
        response_json = json.loads(response.data.decode('utf-8'))
        self.assertEqual(response_json,
                         {'message': 'Updated bank', 'bank': [data2, {}]})

        # Verify database info
        bank = BankRepository.get(id=data2['id'])
        self.assertEqual(bank.name, data2['name'])
        self.assertEqual(bank.icon, data2['icon'])
        self.assertEqual(bank.number, data2['number'])

    def test_update_fail(self):
        """ The PUT on /banks with bad ID should not update a bank's info """
        data1 = {'name': 'Test', 'icon': 'Nope', 'number': 'A01', 'id': 1}
        data2 = {'name': 'Test 2', 'icon': 'None', 'number': 'A02', 'id': 1}
        put_data = {i: data2[i] for i in data2 if i != 'id'}
        BankRepository.create(name=data1['name'], icon=data1['icon'],
                              number=data1['number'])
        response = self.client.put(
            '/banks/2',
            content_type='application/json',
            data=json.dumps(put_data)
        )

        # Verify API return
        self.assertEqual(response.status_code, 404)
        response_json = json.loads(response.data.decode('utf-8'))
        self.assertEqual(response_json,
                         {'message': 'Bank with ID 2 not found'})

        # Verify database info
        bank = BankRepository.get(id=data1['id'])
        self.assertEqual(bank.name, data1['name'])
        self.assertEqual(bank.icon, data1['icon'])
        self.assertEqual(bank.number, data1['number'])

    def test_delete(self):
        """ The DEL on /banks should delete a bank """
        data1 = {'name': 'Test', 'icon': 'Nope', 'number': 'A01', 'id': 1}
        data2 = {'name': 'Test', 'icon': 'None', 'number': 'A02', 'id': 2}
        BankRepository.create(name=data1['name'], icon=data1['icon'],
                              number=data1['number'])
        BankRepository.create(name=data2['name'], icon=data2['icon'],
                              number=data2['number'])
        bank = BankRepository.get(id=data1['id'])
        self.assertEqual(bank.id, data1['id'])

        response = self.client.delete('/banks/{}'.format(data1['id']))

        # Verify API return
        self.assertEqual(response.status_code, 202)
        response_json = json.loads(response.data.decode('utf-8'))
        self.assertEqual(response_json,
                         {'message': 'Deleted bank', 'bank': [data1, {}]})

        # Verify database info
        bank = BankRepository.get(id=data1['id'])
        self.assertEqual(bank, None)

    def test_delete_fail(self):
        """ The DEL on /banks should delete a bank """
        data1 = {'name': 'Test', 'icon': 'Nope', 'number': 'A01', 'id': 1}
        data2 = {'name': 'Test', 'icon': 'None', 'number': 'A02', 'id': 2}
        BankRepository.create(name=data1['name'], icon=data1['icon'],
                              number=data1['number'])
        BankRepository.create(name=data2['name'], icon=data2['icon'],
                              number=data2['number'])
        bank = BankRepository.get(id=data1['id'])
        self.assertEqual(bank.id, data1['id'])

        response = self.client.delete('/banks/3')

        # Verify API return
        self.assertEqual(response.status_code, 404)
        response_json = json.loads(response.data.decode('utf-8'))
        self.assertEqual(response_json,
                         {'message': 'Bank with ID 3 not found'})

        # Verify database info
        bank = BankRepository.get(id=data1['id'])
        self.assertNotEqual(bank, None)
        bank = BankRepository.get(id=data2['id'])
        self.assertNotEqual(bank, None)
