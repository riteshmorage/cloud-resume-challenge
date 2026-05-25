# ☁️ Cloud Resume Challenge - Serverless Portfolio Website

A serverless portfolio website built on AWS, featuring a real-time visitor counter, global CDN delivery, and automated monitoring with email alerts.

## 🏗️ Architecture

```
                        ┌──────────────┐
                        │   Visitor    │
                        └──────┬───────┘
                               │
                        ┌──────▼───────┐
                        │  CloudFront  │  CDN + HTTPS
                        │  (Global)    │
                        └──────┬───────┘
                               │
                        ┌──────▼───────┐
                        │     S3       │  Static Website Hosting
                        │ (index.html) │
                        └──────┬───────┘
                               │ JS fetch()
                        ┌──────▼───────┐
                        │  API Gateway │  REST Endpoint
                        │  (/visitor)  │
                        └──────┬───────┘
                               │ Trigger
                        ┌──────▼───────┐
                        │   Lambda     │  Python Function
                        │ (counter)    │  Read → +1 → Write
                        └──────┬───────┘
                               │
                        ┌──────▼───────┐
                        │   DynamoDB   │  Visitor Count Table
                        └──────────────┘

          ┌──────────────┐         ┌─────────┐
          │  CloudWatch  │─Alarm──▶│   SNS   │──▶ 📧 Email
          │  (Monitor)   │         │ (Alert) │
          └──────────────┘         └─────────┘
```

## 🛠️ AWS Services Used

| Service | Purpose | Why This Service? |
|---------|---------|-------------------|
| **S3** | Host static website files | Cheap, durable (99.999999999%), no server management |
| **CloudFront** | CDN + HTTPS | Global delivery, free SSL certificate, faster load times |
| **Lambda** | Visitor counter logic | Serverless, pay-per-invocation, auto-scales |
| **API Gateway** | REST API endpoint | Bridges browser to Lambda, handles HTTP routing |
| **DynamoDB** | Store visitor count | Millisecond latency, serverless, auto-scales |
| **CloudWatch** | Monitor errors & latency | Observability — know when things break |
| **SNS** | Email alerts | Push notifications when CloudWatch detects issues |
| **IAM** | Roles & permissions | Security — least privilege access for Lambda |

## 📁 Project Structure

```
cloud-resume-challenge/
  ├── src/                        # Website files (deployed to S3)
  │   ├── index.html              # Portfolio page
  │   ├── style.css               # Styling & animations
  │   ├── script.js               # Visitor counter & animations
  │   ├── config.js               # API URL (GITIGNORED - private)
  │   └── config.example.js       # Config template (pushed to GitHub)
  ├── lambda/                     # Lambda function
  │   └── visitor_counter.py      # Python handler
  ├── .gitignore                  # Excludes sensitive files
  └── README.md                   # This file
```

## 🔒 Privacy & Security

The following files are **excluded from GitHub** via `.gitignore`:

| File | Why It's Private |
|------|-----------------|
| `config.js` | Contains the live API Gateway URL (specific to my AWS account) |
| `distribution-config.json` | Contains S3 bucket name and CloudFront settings |
| `*.zip` | Build artifacts — can be regenerated from source |

Anyone cloning this repo should:
1. Copy `config.example.js` → `config.js`
2. Replace `YOUR_API_ID` with their own API Gateway ID
3. Deploy the Lambda function and DynamoDB table

## 🚀 How It Works

1. **S3** hosts the static website (HTML, CSS, JS)
2. **CloudFront** distributes the website globally with HTTPS
3. When a visitor loads the page, **JavaScript** calls the API Gateway endpoint
4. **API Gateway** triggers the **Lambda** function
5. **Lambda** reads the current count from **DynamoDB**, increments it by 1, and saves it back
6. The new count is returned and displayed on the website with an animated counter
7. **CloudWatch** monitors Lambda and API Gateway for errors
8. If errors are detected, **SNS** sends an email alert

## 💡 Key Design Decisions

- **Separate config.js** — API URLs are environment-specific and shouldn't be in source control
- **AWS_PROXY integration** — Lets Lambda handle request/response format directly, reducing API Gateway configuration complexity
- **PAY_PER_REQUEST DynamoDB** — No minimum cost; only pay for actual reads/writes
- **Custom origin (S3 website endpoint)** — Properly handles default documents and routing

## 👤 Author

**Ritesh Morage** — Aspiring Cloud Engineer | AWS Enthusiast
