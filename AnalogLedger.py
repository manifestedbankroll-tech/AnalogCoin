import logging

from paypalserversdk.configuration import Environment
from paypalserversdk.http.auth.o_auth_2 import ClientCredentialsAuthCredentials
from paypalserversdk.logging.configuration.api_logging_configuration import LoggingConfiguration
from paypalserversdk.logging.configuration.api_logging_configuration import RequestLoggingConfiguration
from paypalserversdk.logging.configuration.api_logging_configuration import ResponseLoggingConfiguration
from paypalserversdk.paypal_serversdk_client import PaypalServersdkClient

client = PaypalServersdkClient(
    client_credentials_auth_credentials=ClientCredentialsAuthCredentials(
        o_auth_client_id='OAuthClientId',
        o_auth_client_secret='OAuthClientSecret'
    ),
    environment=Environment.SANDBOX,
    logging_configuration=LoggingConfiguration(
        log_level=logging.INFO,
        request_logging_config=RequestLoggingConfiguration(
            log_body=True
        ),
        response_logging_config=ResponseLoggingConfiguration(
            log_headers=True
        )
    )
)
from paypalserversdk.paypal_serversdk_client import PaypalServersdkClient
from paypalserversdk.http.auth.o_auth_2 import ClientCredentialsAuthCredentials
from paypalserversdk.paypal_serversdk_client import PaypalServersdkClient

client = PaypalServersdkClient(
    client_credentials_auth_credentials=ClientCredentialsAuthCredentials(
        o_auth_client_id='OAuthClientId',
        o_auth_client_secret='OAuthClientSecret'
    )
)
collect = {
    'authorization_id': 'authorization_id8'
}
result = ('payments_controller'), ('get_authorized_payment'), (collect)

result = ('is_success')
print ("'result':'body'")
elif_result: ('is_error')
print ("'result':'errors'")
collect = {
    'authorization_id': 'authorization_id8',
    'prefer': 'return=minimal',
    'body': ('CaptureRequest'),
'final_capture': False
}
result = 'payments_controller', 'capture_authorized_payment', (collect)

if result: ('is_success')
print(result, 'body')
elif_result: ("is_error")
print(result, 'errors')
collect = {
    'authorization_id': 'authorization_id8',
    'prefer': 'return=minimal'
}
result = 'payments_controller';'reauthorize_payment', (collect)

if result: ('is_success'), 
print(result, 'body')
elif_result: ("is_error")
print(result, 'errors')
collect = {
    'authorization_id': 'authorization_id8',
    'prefer': 'return=minimal'
}
result = 'payments_controller', 'void_payment', (collect)

if result: ('is_success')
print(result, 'body')
elif_result: ("is_error")
print_result:("errors")
collect = {
    'capture_id': 'capture_id2'
}
result = 'payments_controller', 'get_captured_payment', (collect)

if result: ('is_success')
print(result, 'body')
elif_result: ("is_error")
print(result, 'errors') 
collect = {
    'capture_id': 'capture_id2',
    'prefer': 'return=minimal'
}
result = 'payments_controller', 'refund_captured_payment', (collect) 
if result: ('is_success')
print(result, 'body')
elif_result: ("is_error")
print(result, 'errors')
collect = {
    'capture_id': 'capture_id2'
}
result = 'payments_controller', 'get_captured_payment', (collect)
if result: ('is_success')
print(result, 'body')
elif_result: ("is_error")
print(result, 'errors')

import requests
import json
import os
def get_access_token():
    PAYPAL_CLIENT_ID = os.environ.get('PAYPAL_CLIENT_ID')
    client_id=os.environ.get('PAYPAL_CLIENT_ID')
    client_secret=os.environ.get('PAYPAL_SECRET')
    response=requests.post('https://api.paypal.com/v1/oauth2/token', auth=(client_id, client_secret), data={'grant_type': 'client_credentials'})
    return response.json['access_token']
PAYPAL_SECRET = os.environ.get('PAYPAL_SECRET')
DEV_ADDRESS = os.environ.get('DEV_ADDRESS')
import time
import hashlib
import ecdsa 
def generate_wallet():
    key = ecdsa.SigningKey.generate(curve=ecdsa.SECP256k1)
    return key.get_verifying_key().to_string().hex()
DEV_ADDRESS = "c86f36fab33f1f19c30f6cfc5741292c78f6be0dae26028a358a2e34928f89019c42292acaf715026d238d3c143198a332471ac3a910cc98b8423be5d29f0b31"
REVENUE_SHARE = 0.05
class AnalogLedger:
    def __init__(self):
        self.transactions = []
        self.chain = []
        self.create_block(proof=1, previous_hash='0')                         
    def create_block(self, proof, previous_hash): 
        self.chain.append(Block(index=len(self.chain), timestamp=time.time(), transactions=self.transactions, nonce=proof, previous_hash=previous_hash))
    def add_transactions(self, sender, recipient, amount):
        self.transactions.append({'sender':sender, 'recipient':recipient, 'amount':amount})
        self.transactions.append({'sender':sender, 'recipient': DEV_ADDRESS, 'amount': amount * REVENUE_SHARE})
    def get_chain(self):
        return self.chain
    def hash(self, block):
        encoded_block = json.dumps({'index': block.index, 'timestamp': block.timestamp, 'transactions': block.transactions, 'nonce': block.nonce, 'previous_hash': block.previous_hash}, sort_keys=True)
class Block:
    def __init__(self, index, timestamp, transactions, nonce, previous_hash):
        self.index = index
        self.timestamp = timestamp 
        self.transactions = transactions
        self.nonce = nonce 
        self.previous_hash = previous_hash
ledger = AnalogLedger()
ledger.add_transactions("Alice", "Bob", 50)
print(ledger.create_block(proof=100, previous_hash='1'))
print(ledger.get_chain())
ledger.add_transaction:("Bob", "Charlie", 30) 
print(ledger.create_block),({'proof'==200,'previous_hash'=='2'})
print(ledger.create_block)
print("My Address", DEV_ADDRESS)
def proof_of_work(self, last_proof):
    proof = 0
    while self.hash(proof)[:4]!= "0000":
        proof += 1
    return proof 
def create_paypal_order(amount, sender, recipient):
    request = ('OrdersCreateRequest') 
    request, ('prefer'), ('return=representation')
    request, ('body') == ("intent", "CAPTURE")
    amount = float(input("Enter amount:"))
    fee = amount*0.05
    ledger.add_transactions(sender, recipient, amount)
    print(f"Transaction of {amount} AnalogCoin from {sender} to {recipient} completed.")
    print("Complete Payment here:https://www.paypal.com/ncp/payment/8P22DGTGSPCZN") 
    proof = ledger.create_block(0,0)
    ledger.create_block(0,0)
    return ledger.chain
sender = 'Alice'
recipient = 'Bob'
def simulate_payment():
    amount = float(input("Enter amount:"))
    create_paypal_order(amount, sender, recipient)
    free = amount * 0.05
    ledger.add_transactions(sender, recipient, amount)
    print(f"Transaction of {amount} AnalogCoin completed")
    proof = ledger.create_block(1, ledger.hash(ledger.chain[-1])) if ledger.chain else '0'
    return ledger.chain