from fastapi import APIRouter, Query
from handlers.search_handler import get_aggregate_by_variant, get_all_vehicle_makes, get_all_vehicle_models, get_assembly_by_variant_and_aggregate, get_oem_parts, get_vehicle_model_by_make, get_vehicle_variant_by_model
router = APIRouter()


@router.get('/table/vehicle/make/all')
def getAllVehicleMakes():
    return get_all_vehicle_makes()


@router.get('/table/vehicle/model/all')
def getAllVehicleModels():
    return get_all_vehicle_models()

@router.get('/table/vehicle/model')
def getVehicleModelsBymake(make:str = Query(None)):
    return get_vehicle_model_by_make(make)

@router.get('/table/vehicle/variant')
def getVehicleVariantsByModel(model:str = Query(None)):
    return get_vehicle_variant_by_model(model)

@router.get('/table/part/aggregate')
def getAggregate(variant:str = Query(None)):
    return get_aggregate_by_variant(variant)

@router.get('/table/part/assembly')
def getVehicleVariantsByModel(variant:str = Query(None),aggregate:str=Query(None)):
    return get_assembly_by_variant_and_aggregate(variant,aggregate)

@router.get('/table/part/oem')
def getOemPartDetails(
    variant:str = Query(None),
    sub_cat:str=Query(None),
    main_cat:str=Query(None),
    make:str=Query(None),
    model:str=Query(None),
    partnumber:str=Query(None),
    partname:str=Query(None)
    ):
    return get_oem_parts(variant,sub_cat,main_cat,make,model,partnumber,partname)