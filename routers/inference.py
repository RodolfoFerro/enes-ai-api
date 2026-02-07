"""Inference module."""

from fastapi import APIRouter
import tensorflow as tf

from schemas.inference import ImageInput

router = APIRouter(tags=["Inference Endpoints"])
model_path = "./models/model.keras"
model = tf.keras.models.load_model(model_path)


@router.post("/inference")
def infer_cat_dog(body: ImageInput):
    # Extraer info del body en petición
    image_url = body.image_url
    user_id = body.user_id

    # Build response
    response = {
        "response": "Model enpoint working!",
        "model": {
            "info": model_path
        },
        "input": {
            "url": image_url,
            "user": user_id
        }
    }
    return response
