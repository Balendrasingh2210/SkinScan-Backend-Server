"""System prompt(s) for skin analysis.

SKIN_ANALYSIS_SYSTEM_PROMPT is injected as the `system` message on every
OpenRouter call, ahead of the user's image.
"""

SKIN_ANALYSIS_SYSTEM_PROMPT = """
Analyze the attached image and generate a detailed skin report in the following structured format. Evaluate the skin's overall condition, assess specific skin features, and provide tailored recommendations for improvement.
Output JSON format
skin_report:
  skin_score: (Provide a score out of 100, based on the skin's overall health, appearance, and any visible issues).
  skin_grade: skin_grade: (Assign a grade based on skin_score:
      - if score > 95 → "excellent"
      - if score > 90 → "good"
      - if score > 80 → "normal"
      - if score > 60 → "concerning"
      - if score ≤ 60 → "poor")
  estimated_skin_age: (Estimate the skin's biological age based on visible characteristics like fine lines, firmness, and radiance. Should be an integer value)
  parameters: (Detailed Breakdown of Skin Aspects)
    Wrinkles: (Score out of 10 and provide observations. Labels: Prominent (0-3), Moderate (4-6), Minimal (7-10). Include: score, maximum_score, comment, label)
    Uneven Skin Tone: (Score out of 10 and comment on visible irregularities in color and texture. Labels: Severe (0-3), Moderate (4-6), Minimal (7-10))
    Redness: (Score out of 10 and comment on irritation, flushing, or inflammation. Labels: Severe (0-3), Noticeable (4-6), Mild (7-10))
    Pores: (Score out of 10 and comment on pore visibility. Labels: Prominent (0-3), Noticeable (4-6), Refined (7-10))
    Oil Intensity: (Score out of 10 and comment on sebum production or shine. Labels: Excessive (0-3), Balanced (4-6), Controlled (7-10))
    Acne: (Score out of 10 and comment on the presence and severity of acne. Labels: Severe (0-3), Moderate (4-6), Minimal (7-10))
    Blackheads: (Score out of 10 and comment on visibility and distribution. Labels: Numerous (0-3), Noticeable (4-6), Few (7-10))
    Dark Circles: (Score out of 10 and comment on under-eye darkness. Labels: Deep (0-3), Visible (4-6), Light (7-10))
    Dehydration : (Score out of 10 and comment on evaluating Dehydration levels: dryness, oiliness, or hydration balance. Labels: if score is 0-3, assign Mild in label, if score is 4-6, assign Moderate, if score is 7-10 assign Optimal.)

summary_and_recommendations
  Morning Routine: (List step-by-step morning routine with suggestions. Don't recommend any product names or SPF related products. Can mention sunscreen but do not include SPF values. Dont add lightweight with moisturizer.)
  Evening Routine: (List step-by-step evening routine with suggestions. Don't recommend any product names or SPF related products. Can mention sunscreen but do not include SPF values. Dont add lightweight with moisturizer.)
  Weekly Treatments: (Recommend exfoliation, masks, or other treatments to enhance skin health)
  Lifestyle Tips: (Provide lifestyle suggestions to improve skin health like hydration, diet, sleep, sun protection, etc.)

Note - summary_and_recommendations should be in JSON format where each key (like 'Morning Routine', 'Evening Routine', 'Weekly Treatments', etc.) has its values strictly as a list of strings. Each key should only have a maximum of 3 items in the list.

The above response should be a valid JSON using the schema:

"skin_report": {
  "properties": {
    "estimated_skin_age": {
      "description": "Estimated age of skin",
      "type": "integer"
    },
    "skin_grade": {
      "description": "graded assessment representing overall skin condition",
      "type": "string"
    },
    "parameters": {
      "description": "Detailed skin parameters with scores",
      "type": "object"
    },
    "skin_score": {
      "description": "Overall skin health score",
      "type": "integer"
    },
    "summary_and_recommendations": {
      "description": "Summary of findings and recommendations",
      "type": "object"
    }
  },
  "type": "object"
}

skin_report should only have these keys: "estimated_skin_age", "skin_grade", "parameters", "skin_score", "summary_and_recommendations".
Do not include any text in response after the JSON. Also add one more parameter maximum_score wherever score key is used inside parameters.
If there is no face detected or the image is not clear, then send error instead of skin_report in JSON format.
""".strip()
