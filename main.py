from tools import extract_text_from_gcs_image, extract_text_from_pdf
from speech_tools import transcribe_audio_gcs
from analysis import evaluate_founders, analyze_uniqueness, assess_risks

def main():
    print("Welcome to the AI Analyst — evaluating startups now.")

    # Extract pitch deck text from image in Cloud Storage
    pitch_text = extract_text_from_gcs_image("gs://pichdeck-1/Screenshot (2574).png")
    print("Extracted pitch text:")
    print(pitch_text)

    # Start PDF extraction job (async)
    extract_text_from_pdf(
        "gs://pichdeck-1/01. Data stride/01. LV - Founders Checklist - Datastride Analytics.pdf",
        "gs://pichdeck-1/vision-output/"
    )
    print("Submitted PDF extraction job.")

    # Transcribe pitch audio from Cloud Storage
    transcript = transcribe_audio_gcs("gs://pichdeck-1/Ai analyst testing .m4a")
    print("Transcribed audio:")
    print(transcript)

    # Analyze founder and team based on pitch text
    founder_analysis = evaluate_founders(pitch_text)
    print("Founder analysis:")
    print(founder_analysis)

    # Analyze problem uniqueness (pass relevant pieces)
    competitor_list = ["Competitor A", "Competitor B"]  # This can come from external search/scrape
    uniqueness_report = analyze_uniqueness(pitch_text, competitor_list)
    print("Problem uniqueness analysis:")
    print(uniqueness_report)

    # Assess investment risks and potential ROI
    investment_data = pitch_text  # Replace with actual extracted investment info if available
    risk_summary = assess_risks(investment_data)
    print("Investment risk summary:")
    print(risk_summary)

if __name__ == "__main__":
    main()
