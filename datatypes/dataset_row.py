class DatasetRow:
    def __init__(
        self,
        price_tomans: int,
        area_sqm: int,
        year_built: int,
        num_rooms: int,
        building_total_floors: int,
        unit_floor: int,
        has_elevator: int,
        has_parking: int,
        has_storage_unit: int,
        neighborhood_scale: float,
    ):
        self.price_tomans = price_tomans
        self.area_sqm = area_sqm
        self.year_built = year_built
        self.num_rooms = num_rooms
        self.building_total_floors = building_total_floors
        self.unit_floor = unit_floor
        self.has_elevator = has_elevator
        self.has_parking = has_parking
        self.has_storage_unit = has_storage_unit
        self.neighborhood_scale = neighborhood_scale
