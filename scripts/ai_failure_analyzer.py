
import sys

def analyze_failure(error_message):
    error = error_message.lower()

    print("\n========== CI/CD FAILURE ANALYSIS ==========")

    if "modulenotfounderror" in error or "no module named" in error:
        issue = "Required Python module is missing."
        fix = "Check requirements.txt and install the missing dependency."

    elif "dockerfile" in error or "docker build" in error:
        issue = "Docker image build problem."
        fix = "Verify Dockerfile instructions, dependencies and file paths."

    elif "unauthorized" in error or "authentication required" in error:
        issue = "Docker Hub authentication failed."
        fix = "Verify DOCKERHUB_USERNAME and DOCKERHUB_TOKEN GitHub secrets."

    elif "permission denied" in error:
        issue = "Permission problem detected."
        fix = "Review file permissions and GitHub Actions permissions."

    elif "connection refused" in error:
        issue = "Application connection failed."
        fix = "Check whether the application or required service is running."

    elif "timeout" in error:
        issue = "Pipeline operation timed out."
        fix = "Check network connectivity and increase timeout if necessary."

    elif "assertionerror" in error or "test failed" in error:
        issue = "Automated test failed."
        fix = "Review application code and expected test results."

    else:
        issue = "Unknown pipeline failure."
        fix = "Review the complete GitHub Actions error logs."

    print("Detected Issue:", issue)
    print("Suggested Fix:", fix)
    print("============================================")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        analyze_failure(" ".join(sys.argv[1:]))
    else:
        print("Usage: python ai_failure_analyzer.py <error_message>")
