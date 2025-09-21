from google.cloud import vision

def extract_text_from_gcs_image(gcs_uri):
    client = vision.ImageAnnotatorClient()
    image = vision.Image()
    image.source.image_uri = gcs_uri  # Use GCS path here directly

    response = client.text_detection(image=image)

    if response.error.message:
        raise Exception(f"Vision API Error: {response.error.message}")

    texts = response.text_annotations
    return texts[0].description if texts else ""
from google.cloud import storage

from google.cloud import vision

def extract_text_from_pdf(input_gcs_uri, output_gcs_uri):
    client = vision.ImageAnnotatorClient()
    gcs_source = vision.GcsSource(uri=input_gcs_uri)
    input_config = vision.InputConfig(gcs_source=gcs_source, mime_type='application/pdf')
    gcs_destination = vision.GcsDestination(uri=output_gcs_uri)
    output_config = vision.OutputConfig(gcs_destination=gcs_destination, batch_size=1)
    async_request = vision.AsyncAnnotateFileRequest(
        features=[vision.Feature(type_=vision.Feature.Type.DOCUMENT_TEXT_DETECTION)],
        input_config=input_config, output_config=output_config)
    operation = client.async_batch_annotate_files(requests=[async_request])
    print("Waiting for Vision API to complete...")
    operation.result(timeout=300)
    print("Done! Extracted text.")

# Usage:
extract_text_from_pdf(
    "gs://pichdeck-1/01. Data stride/01. LV - Founders Checklist - Datastride Analytics.pdf",
    "gs://pichdeck-1/vision-output/"
)
