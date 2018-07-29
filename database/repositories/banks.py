#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CashPy
Copyright 2018 Alexandre Martins (a.k.a Maral Afris). All rights reserved.
"""
import logging

from models import BankModel


logger = logging.getLogger(__name__)


class BankRepository:
    """ The repository for the bank model """

    @staticmethod
    def get(id):
        """ Query a bank by ID """
        bank = BankModel.query.filter_by(id=id).first()
        logger.debug('Get id:%d, got:%s', id, bank)
        return bank

    @staticmethod
    def get_all():
        """ Query all banks """
        banks = BankModel.query.all()
        logger.debug('Get all, got:%s', banks)
        return banks

    def update(self, id, name, icon, number):
        """ Update the bank """
        bank = self.get(id)
        logger.debug('update ID %d: got:%s', id, bank)
        if not bank:
            return None
        bank.name = name if name else bank.name
        bank.number = number if number else bank.number
        bank.icon = icon if icon else bank.icon
        logger.debug('update ID %d: now:%s', id, bank)
        return bank.save()

    @staticmethod
    def create(name, icon, number):
        """ Create a bank user """
        logger.debug('create: name:%s icon:%s number:%s',
                     name, icon, number)
        bank = BankModel(name=name, icon=icon, number=number)
        return bank.save()

    def delete(self, id):
        """ Delete an bank based on the sent id """
        bank = self.get(id)
        logger.debug('delete ID %d, was:%s', id, bank)
        if not bank:
            return None
        old_bank = bank
        bank.delete()
        return old_bank
