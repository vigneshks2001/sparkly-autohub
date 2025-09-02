from sqlalchemy import Boolean, Column, Integer, String, Text
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class VehicleMake(Base):
    __tablename__ = "vehicle_make"
    __table_args__ = {'schema': 'autodb'}

    def as_dict(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}

    id = Column(Integer, primary_key=True)
    make_code = Column(Text, nullable=False)
    make_name = Column(Text, nullable=False)
    ori_url = Column(Text, nullable=False)
    tile_logo = Column(String)
    short_logo = Column(String)
    color_code = Column(String)
    show_in_web = Column(Boolean, default=False)


class VehicleModel(Base):
    __tablename__ = "vehicle_model"
    __table_args__ = {'schema': 'autodb'}

    def as_dict(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}

    def as_models_dict(self):
        return {"make_code": getattr(self, "make_code"), "model_code": getattr(self, "model_code"),
                "model_name": getattr(self, "model_name"), "image_url": getattr(self, "image_url")}

    id = Column(Integer, primary_key=True)
    make_code = Column(Text, nullable=False)
    model_code = Column(Text, nullable=False)
    model_sub_code = Column(Text, nullable=False)
    type_code = Column(Text, nullable=False)
    model_name = Column(Text, nullable=False)
    model_sub_name = Column(Text, nullable=False)
    model_type = Column(Text, nullable=False)
    ori_url = Column(Text, nullable=False)
    image_url = Column(Text, nullable=False)


class VehicleVariant(Base):
    __tablename__ = "vehicle_variant"
    __table_args__ = {'schema': 'autodb'}

    def as_dict(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}

    id = Column(Integer, primary_key=True)
    make_code = Column(Text, nullable=False)
    model_code = Column(Text, nullable=False)
    model_sub_code = Column(Text, nullable=False)
    variant_code = Column(Text, nullable=False)
    body_type_code = Column(Text, nullable=False)
    fuel_type_code = Column(Text, nullable=False)
    variant_name = Column(Text, nullable=False)
    production_start_year = Column(Text, nullable=False)
    production_start_date = Column(Text, nullable=False)
    production_end_year = Column(Text, nullable=False)
    production_end_date = Column(Text, nullable=False)
    engine_type = Column(Text, nullable=False)
    chassis_type = Column(Text, nullable=False)
    region = Column(Text, nullable=False)
    ori_url = Column(Text, nullable=False)
    
    
class OemParts(Base):
    __tablename__ = "oem_parts"
    __table_args__ = {'schema': 'autodb'}

    def as_dict(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}

    def as_aggregate_dict(self):
        return {"aggregate_name": getattr(self, "aggregate_name")}

    def as_assembly_dict(self):
        return {"assembly_name": getattr(self, "assembly_name"),
                "assembly_image": getattr(self, "assembly_image")}

    id = Column(Integer, primary_key=True)
    vehicle_make_code = Column(Text, nullable=False)
    vehicle_model_code = Column(Text, nullable=False)
    vehicle_model_sub_code = Column(Text, nullable=False)
    vehicle_variant_code = Column(Text, nullable=False)
    aggregate_name = Column(Text, nullable=False)
    assembly_name = Column(Text, nullable=False)
    part_number = Column(Text, nullable=False)
    desc = Column(Text, nullable=False)
    qty = Column(Text, nullable=False)
    assembly_image = Column(Text, nullable=False)
    fig_no = Column(Text, nullable=False)
    boodmo_url = Column(Text, nullable=False)