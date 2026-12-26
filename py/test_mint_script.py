"""Run from the repository root: python -m unittest discover -s py"""

import unittest

from eth_account import Account
from eth_utils import keccak
from mint_script import SignatureType, sign_order_hash

# Dummy key for tests only, never fund it
ACCOUNT = Account.from_key("0x" + "01" * 32)
# With this key, the signature's r starts with a zero byte
ORDER_HASH = keccak(text="order-270")


class SignOrderHashTest(unittest.TestCase):
    def test_signature_keeps_leading_zero_byte(self):
        signature = sign_order_hash(ACCOUNT, ORDER_HASH)

        self.assertEqual(signature.signature_type, SignatureType.EIP712)
        self.assertEqual(len(signature.signature_bytes), 65)
        self.assertEqual(signature.signature_bytes[0], 0)

    def test_signature_recovers_to_signer(self):
        signature = sign_order_hash(ACCOUNT, ORDER_HASH)

        # pylint: disable=protected-access,no-value-for-parameter
        signer = Account._recover_hash(ORDER_HASH, signature=signature.signature_bytes)
        self.assertEqual(signer, ACCOUNT.address)


if __name__ == "__main__":
    unittest.main()
