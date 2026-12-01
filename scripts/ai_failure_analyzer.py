
import sys

def analyze_failure(error_message):
    error = error_message.lower()

    print("\n===== AI-ASSISTED PIPELINE FAILURE ANALYSIS =====")

    if "modulenotfounderror" in error:
        print("Issue: Required Python module is missing.")
        print("Suggested Fix: Check requirements.txt and install dependencies.")

    elif "assertionerror" in error:
        print("Issue: Automated test assertion failed.")
        print("Suggested Fix: Review application logic and expected test results.")

    elif "dockerfile" in error:
        print("Issue: Docker build configuration problem.")
        print("Suggested Fix: Verify Dockerfile instructions and file paths.")

    elif "permission denied" in error:
        print("Issue: Permission problem detected.")
        print("Suggested Fix: Review file permissions and workflow access.")

    else:
        print("Issue: Unknown pipeline failure.")
        print("Suggested Fix: Review the complete GitHub Actions error logs.")

    print("=================================================")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        analyze_failure(" ".join(sys.argv[1:]))
    else:
        print("Usage: python ai_failure_analyzer.py <error_message>")
