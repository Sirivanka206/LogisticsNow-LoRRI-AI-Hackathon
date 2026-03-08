import random

def negotiate(shipper_max, carrier_min):

    rounds = []
    offer = carrier_min

    for i in range(5):

        # AI gradually increases offer
        increment = random.randint(200,500)
        offer += increment

        rounds.append(offer)

        if offer >= shipper_max:
            deal = (offer + shipper_max) // 2
            return rounds, deal

    return rounds, None