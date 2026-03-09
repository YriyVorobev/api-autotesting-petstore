from config.stages import get_stage

class EndpointsStore:

    STAGE = get_stage()

    CREATE_ORDER = f"{STAGE}/store/order"