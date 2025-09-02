import json
import traceback
from utilities.database import Database
from models.search_models import OemParts, VehicleMake, VehicleModel, VehicleVariant 
from fastapi.responses import JSONResponse
from utilities.logging_utill import LoggingUtil
log = LoggingUtil.get_logger(__name__)

headers = {
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Credentials": 'true',
    "Access-Control-Allow-Methods": "GET,HEAD,OPTIONS,POST,PUT",
    "Access-Control-Allow-Headers": "Access-Control-Allow-Headers, Origin,Accept, X-Requested-With, Content-Type, Access-Control-Request-Method, Access-Control-Request-Headers"
}

def get_all_vehicle_makes():
    db = Database()
    session = db.get_session()
    try:
        log.info(f"Initiating GetAllVehicleMakes API Call")

        result = session.query(VehicleMake).all()
        result_dict = [make.as_dict() for make in result]
        response = {
            "statusCode": 200,
            "headers": headers,
            "body": json.dumps(result_dict)
        }
        log.info("Successfully returned data for GetAllVehicleMakes API Call")
        return JSONResponse(status_code=200,headers=headers,content=response)
    except Exception as e:
        session.rollback()
        exception = {}
        exception['err_message'] = str(e)
        exception['type'] = type(e).__name__
        exception['stackTrace'] = str(traceback.format_exc()).replace('\n', ' ')
        response = {
            "statusCode": 500,
            "headers":headers,
            "body": json.dumps(exception)
        }
        log.error('Exception occurred: ' + json.dumps(exception).replace('"', '').replace('\\', ''))
        return JSONResponse(status_code=500,headers=headers,content=response)
    finally:
        session.close()


def get_all_vehicle_models():
    db = Database()
    session = db.get_session()
    try:
        log.info(f"Initiating GetAllVehicleModels API Call")
        result = session.query(VehicleModel).distinct(VehicleModel.model_code, VehicleModel.model_name)
        result_dict = [model.as_models_dict() for model in result]
        response = {
            "statusCode": 200,
            "headers": headers,
            "body": json.dumps(result_dict)
        }
        log.info("Successfully returned data for GetAllVehicleModels API Call")
        return JSONResponse(status_code=200,headers=headers,content=response)
    except Exception as e:
        session.rollback()
        exception = {}
        exception['err_message'] = str(e)
        exception['type'] = type(e).__name__
        exception['stackTrace'] = str(traceback.format_exc()).replace('\n', ' ')
        response = {
            "statusCode": 500,
            "headers":headers,
            "body": json.dumps(exception)
        }
        log.error('Exception occurred: ' + json.dumps(exception).replace('"', '').replace('\\', ''))
        return JSONResponse(status_code=500,headers=headers,content=response)
    
    finally:
        session.close()
        
def get_vehicle_model_by_make(make):
    db = Database()
    session = db.get_session()
    try:
        make = make
        log.info(f"Initiating GetVehicleModelsByMake API Call with params {make}")
        if not make:
            response = {
                "statusCode": 400,
                "headers": headers,
                "body": json.dumps("make parameter is missing")
            }
            return JSONResponse(status_code=400,headers=headers,content=response)
        
        result = session.query(VehicleModel).distinct(VehicleModel.model_code, VehicleModel.model_name).filter(
            VehicleModel.make_code == make)
        result_dict = [model.as_models_dict() for model in result]
        response = {
            "statusCode": 200,
            "headers": headers,
            "body": json.dumps(result_dict)
        }
        log.info("Successfully returned data for GetVehicleModelsByMake API Call")
        return JSONResponse(status_code=200,headers=headers,content=response)
    except Exception as e:
        session.rollback()
        exception = {}
        exception['err_message'] = str(e)
        exception['type'] = type(e).__name__
        exception['stackTrace'] = str(traceback.format_exc()).replace('\n', ' ')
        response = {
            "statusCode": 500,
            "headers":headers,
            "body": json.dumps(exception)
        }
        log.error('Exception occurred: ' + json.dumps(exception).replace('"', '').replace('\\', ''))
        return JSONResponse(status_code=500,headers=headers,content=response)


def get_vehicle_variant_by_model(model):
    db = Database()
    session = db.get_session()
    try:
        model = model
        log.info(f"Initiating GetVehicleVariantsByModel API Call with params {model}")
        if not model:
            response = {
                "statusCode": 400,
                "headers": headers,
                "body": json.dumps("model parameter is missing")
            }
            return JSONResponse(status_code=400,headers=headers,content=response)
        
        result = session.query(VehicleModel, VehicleVariant).filter(VehicleModel.model_code == model,
                                                                    VehicleModel.model_sub_code == VehicleVariant.model_sub_code)
        result_dict_list = []
        for model, variant in result:
            result_dict_list.append({"sub_model_code": model.model_sub_code, "sub_model_name": model.model_sub_name,
                                     "model_type": model.model_type,
                                     "variant_code": variant.variant_code, "variant_name": variant.variant_name,
                                     "production_start_year": variant.production_start_year,
                                     "production_end_year": variant.production_end_year})
        response = {
            "statusCode": 200,
            "headers": headers,
            "body": json.dumps(result_dict_list)
        }
        log.info("Successfully returned data for GetVehicleVariantsByModel API Call")
        return JSONResponse(status_code=200,headers=headers,content=response)
    except Exception as e:
        session.rollback()
        exception = {}
        exception['err_message'] = str(e)
        exception['type'] = type(e).__name__
        exception['stackTrace'] = str(traceback.format_exc()).replace('\n', ' ')
        response = {
            "statusCode": 500,
            "headers":headers,
            "body": json.dumps(exception)
        }
        log.error('Exception occurred: ' + json.dumps(exception).replace('"', '').replace('\\', ''))
        return JSONResponse(status_code=500,headers=headers,content=response)
    finally:
        session.close()
        
        

def get_aggregate_by_variant(variant):
    try:
        variant = variant
        log.info(f"Initiating GetAggregate API Call with params {variant}")
        if not variant:
            response = {
                "statusCode": 400,
                "headers": headers,
                "body": json.dumps("variant parameter is missing")
            }
            return JSONResponse(status_code=400,headers=headers,content=response)
        db = Database()
        session = db.get_session()
        result = session.query(OemParts).distinct(OemParts.aggregate_name).filter(
            OemParts.vehicle_variant_code == variant,
            OemParts.part_number.isnot(None), OemParts.vehicle_make_code.isnot(None))
        result_dict = [aggregate.as_aggregate_dict() for aggregate in result]
        response = {
            "statusCode": 200,
            "headers": headers,
            "body": json.dumps(result_dict)
        }
        log.info("Successfully returned data for GetAggregate API Call")
        return JSONResponse(status_code=200,headers=headers,content=response)
    except Exception as e:
        session.rollback()
        exception = {}
        exception['err_message'] = str(e)
        exception['type'] = type(e).__name__
        exception['stackTrace'] = str(traceback.format_exc()).replace('\n', ' ')
        response = {
            "statusCode": 500,
            "headers":headers,
            "body": json.dumps(exception)
        }
        log.error('Exception occurred: ' + json.dumps(exception).replace('"', '').replace('\\', ''))
        return JSONResponse(status_code=500,headers=headers,content=response)
    finally:
        session.close()


def get_assembly_by_variant_and_aggregate(variant,aggregate):
    try:
        variant = variant
        aggregate = aggregate
        log.info(f"Initiating GetAssembly API Call with params")
        if not variant:
            response = {
                "statusCode": 400,
                "headers": headers,
                "body": json.dumps("variant parameter is missing")
            }
            return JSONResponse(status_code=400,headers=headers,content=response)

        if not aggregate:
            response = {
                "statusCode": 400,
                "headers": headers,
                "body": json.dumps("aggregate parameter is missing")
            }
            return JSONResponse(status_code=400,headers=headers,content=response)

        db = Database()
        session = db.get_session()
        result = session.query(OemParts).distinct(OemParts.assembly_name).filter(
            OemParts.vehicle_variant_code == variant,
            OemParts.aggregate_name == aggregate,
            OemParts.part_number.isnot(None), OemParts.vehicle_make_code.isnot(None))
        result_dict = [assembly.as_assembly_dict() for assembly in result]
        response = {
            "statusCode": 200,
            "headers": headers,
            "body": json.dumps(result_dict)
        }
        log.info("Successfully returned data for GetAggregate API Call")
        return JSONResponse(status_code=200,headers=headers,content=response)

    except Exception as e:
        session.rollback()
        exception = {}
        exception['err_message'] = str(e)
        exception['type'] = type(e).__name__
        exception['stackTrace'] = str(traceback.format_exc()).replace('\n', ' ')
        response = {
            "statusCode": 500,
            "headers":headers,
            "body": json.dumps(exception)
        }
        log.error('Exception occurred: ' + json.dumps(exception).replace('"', '').replace('\\', ''))
        return JSONResponse(status_code=500,headers=headers,content=response)
    finally:
        session.close()

    
def get_oem_parts(variant,sub_cat,main_cat,make,model,partnumber,partname):
    try:
        # query_data = event['query']
        # query_data = {"aggregate": "Body", "assembly": "ashtray", "partname": "ashtra", "make": '1', "model": '2', "variant": '5'}
        # query_data = {"partnumber": "4G8857406"}
        log.info(f"Initiating GetParts API Call with params")
        db = Database()
        session = db.get_session()
        result_dict_list = []
        base_result = session.query(OemParts, VehicleMake, VehicleModel, VehicleVariant) \
            .filter(OemParts.vehicle_make_code == VehicleMake.make_code,
                    OemParts.vehicle_model_code == VehicleModel.model_code,
                    OemParts.vehicle_model_sub_code == VehicleModel.model_sub_code,
                    OemParts.vehicle_variant_code == VehicleVariant.variant_code)

        if (main_cat or sub_cat) and not partname:
            log.info("Fetching parts data with variant and main_cat_code/sub_cat_code")
            if not variant:
                response = {
                    "statusCode": 400,
                    "headers": headers,
                    "body": json.dumps("variant parameter is missing")
                }
                return JSONResponse(status_code=400,headers=headers,content=response)

            result = base_result.filter(OemParts.vehicle_variant_code == variant)
            if main_cat:
                log.info(f"Added main_cat filter : {main_cat}")
                result = result.filter(OemParts.aggregate_name == main_cat)
                if sub_cat:
                    log.info(f"Added sub_cat filter : {sub_cat}")
                    result = result.filter(OemParts.assembly_name == sub_cat)

        elif partname:
            log.info("Fetching parts data with partname and variant/main_cat_code/sub_cat_code/make/model/variant")
            result = base_result.filter(OemParts.desc == partname)
            if not result.count():
                log.info("No Data found for Exact PartName, finding data for similar PartName")
                result = base_result.filter(OemParts.desc.ilike(f"%{partname}%"))
            if main_cat:
                log.info(f"Added main_cat filter : {main_cat}")
                result = result.filter(OemParts.aggregate_name == main_cat)
                if sub_cat:
                    log.info(f"Added Assembly filter : {sub_cat}")
                    result = result.filter(OemParts.assembly_name == sub_cat)
            if variant:
                log.info(f"Added Variant filter : {variant}")
                result = result.filter(OemParts.vehicle_variant_code == variant)
            else:
                if model:
                    log.info(f"Added Model filter : {model}")
                    result = result.filter(OemParts.vehicle_model_code == model)
                else:
                    if make:
                        log.info(f"Added Make filter : {make}")
                        result = result.filter(OemParts.vehicle_make_code == make)

        elif partnumber:
            log.info("Fetching parts data with partnumber")
            result = base_result.filter(OemParts.part_number == partnumber)
            if not result.count():
                log.info("No Data found for Exact PartNumber, finding data for similar part number")
                result = base_result.filter(OemParts.part_number.ilike(f"%{partnumber}%"))
        else:
            response = {
                "statusCode": 400,
                "headers": headers,
                "body": json.dumps({
                    "error":"Required Query Params",
                    "category_search": "variant,main_cat,sub_cat params",
                    "part_name_search": "partname (optional: variant, model, make, main_cat, sub_cat)params",
                    "part_number_search": "partnumber params"
                })
            }
            # raise KeyError(f"Required keys are missing in Params : ")
            return JSONResponse(status_code=400,headers=headers,content=response)
            

        for oem, make, model, variant in result.limit(10000):
            result_dict_list.append(
                {"make_code": make.make_code, "make_name": make.make_name, "model_code": model.model_code,
                 "model_name": model.model_name,
                 "sub_model_code": model.model_sub_code, "sub_model_name": model.model_sub_name,
                 "model_type": model.model_type,
                 "variant_code": variant.variant_code, "variant_name": variant.variant_name,
                 "partnumber": oem.part_number, "partname": oem.desc,
                 "aggregate": oem.aggregate_name, "assembly": oem.assembly_name, "qty": oem.qty,
                 "fig_no": oem.fig_no, "assembly_image": oem.assembly_image,
                 "boodmo_url": oem.boodmo_url, "ori_url": ""})

        response = {
            "statusCode": 200,
            "headers": {
                "Access-Control-Allow-Origin": "*",
                "Access-Control-Allow-Credentials": True,
                "Access-Control-Allow-Methods": "GET,HEAD,OPTIONS,POST,PUT",
                "Access-Control-Allow-Headers": "Access-Control-Allow-Headers, Origin,Accept, X-Requested-With, Content-Type, Access-Control-Request-Method, Access-Control-Request-Headers"
            },
            "body": json.dumps(result_dict_list)
        }
        log.info("Successfully returned data for GetParts API Call")
        return response
    except Exception as e:
        exception = {}
        exception['err_message'] = str(e)
        exception['type'] = type(e).__name__
        exception['stackTrace'] = str(traceback.format_exc()).replace('\n', ' ')
        response = {
            "statusCode": 500,
            "body": json.dumps(exception)
        }
        log.error('Exception occurred: ' + json.dumps(exception).replace('"', '').replace('\\', ''))
        return response