
# Known System Limitations

## 1. Introduction

This document describes potential limitations of the Malay Tomyam Restaurant Menu Recommendation Chatbot.

These limitations should be reviewed and confirmed through actual system testing.

## 2. Current Limitations to Evaluate

### 2.1 Dataset Dependency

The chatbot depends on the information available in the restaurant menu and FAQ datasets.

If certain menu information is missing, the chatbot may not be able to provide a complete answer.

### 2.2 Response Accuracy

The LLM may generate responses that are not fully consistent with the available restaurant information.

The system should be evaluated to identify unsupported or inaccurate responses.

### 2.3 Language Understanding

Different ways of asking the same question may affect how the chatbot interprets customer requirements.

### 2.4 API Dependency

The chatbot uses the Groq API for response generation. Its operation may be affected by API availability, network connectivity or usage limits.

### 2.5 Limited Domain

The chatbot is designed for restaurant menu recommendations and related restaurant questions. It is not intended to answer every type of general question.

## 3. Proposed Future Improvements

- Expand and regularly update the restaurant dataset.
- Improve the handling of unsupported questions.
- Improve language understanding.
- Enhance recommendation accuracy.
- Add more evaluation test cases.

## 4. Conclusion

Identifying these limitations helps the development team understand areas that require further testing and improvement.
