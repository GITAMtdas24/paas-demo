from flask import Flask

application = Flask(__name__)

@application.route("/")
def home():
    return """
    <h1>Welcome to My AWS PaaS Experiment</h1>
    <p>Application deployed successfully using AWS Elastic Beanstalk!</p>
    """

if __name__ == "__main__":
    application.run()