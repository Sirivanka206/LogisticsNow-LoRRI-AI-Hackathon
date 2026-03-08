def negotiate(shipper_max, carrier_min):

    rounds = []
    offer = carrier_min

    step = (shipper_max - carrier_min) / 3

    while offer <= shipper_max:

        offer = offer + step
        rounds.append(round(offer,2))

        if offer >= carrier_min:
            return rounds, round(offer,2)

    return rounds, None