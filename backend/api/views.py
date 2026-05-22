from rest_framework.decorators import api_view
from rest_framework.response import Response

from .model_loader import (
    model,
    scaler,
    encoder
)

@api_view(['POST'])
def predict(request):

    try:

        data = request.data

        channel = str(data['Channel']).lower()

        spend = float(data['Spend'])

        duration = float(data['Campaign_Duration'])

        # Encode channel
        channel_encoded = encoder.transform([channel])[0]

        # Create CPC
        cpc = spend / (duration + 1)

        features = [[
            spend,
            duration,
            cpc,
            channel_encoded
        ]]

        scaled_data = scaler.transform(features)

        prediction = model.predict(scaled_data)[0]

        return Response({
            "prediction": round(float(prediction), 2)
        })

    except Exception as e:

        return Response({
            "error": str(e)
        })