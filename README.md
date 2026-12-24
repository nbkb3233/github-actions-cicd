# GitHub Actions CI and Artifact Promotion

A two-job workflow that tests a Python application, packages it once, and verifies the same artifact in a downstream job.

This is a personal learning/demo project, not an implementation from a previous employer. It is designed to be reviewed, run, and extended independently.

## Architecture and how it works

The test job runs on push and pull requests, then packages the tested source. The downstream job depends on success and downloads the same artifact. This demonstrates the build-once pattern without pretending to deploy to a cloud.

## Quick start

Requires Python 3.10+ locally. Push this repository to GitHub with Actions enabled.

```bash
python -m unittest discover -v
python app.py
```

Open the Actions tab after a push to review the workflow and download the build artifact.

## Troubleshooting and limitations

Break a test on a temporary branch to see that packaging and downstream verification are blocked. For production, pin third-party actions to reviewed commit SHAs, add dependency/scanning gates, configure environments, approvals, and OIDC for deployment. This workflow packages and verifies; it does not deploy.

## Interview discussion

Explain what you validated, what you changed, how you would diagnose a failure, and what additional controls would be required before a production rollout. Never claim a production deployment based on this demo alone.
