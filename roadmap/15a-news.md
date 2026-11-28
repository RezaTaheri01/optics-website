# Phase 15A — News & Newsletter System

## Goal

Build a bilingual news publishing and email newsletter system.

The primary goal is to allow website visitors to subscribe using their email address and receive company news, announcements, technical articles, product updates, exhibitions, and events.

Administrators must be able to manage subscribers and distribute news through Wagtail Admin.

## Inspiration

- **Thorlabs:** Technical articles and educational content.
- **Veerayco:** Company news and corporate presentation.
- **Mailchimp:** Newsletter subscription and email campaign workflows.

## Tasks

### 1. Application Architecture

- [ ] Create `apps/news/`.
- [ ] Create `NewsConfig`.
- [ ] Register the application in Django settings.
- [ ] Create `apps/newsletter/`.
- [ ] Create `NewsletterConfig`.
- [ ] Register the newsletter application.
- [ ] Create initial migrations.

### 2. News Publishing

- [ ] Create `NewsIndexPage`.
- [ ] Create `NewsPage`.
- [ ] Configure parent-child restrictions.
- [ ] Add excerpt and featured image.
- [ ] Add publication date and author.
- [ ] Add news categories.
- [ ] Add article body using StreamField.
- [ ] Add SEO metadata.
- [ ] Support English and Persian.
- [ ] Configure Persian RTL.

### 3. Newsletter Subscription

- [ ] Create `NewsletterSubscriber` model.
- [ ] Store subscriber email.
- [ ] Store subscription status.
- [ ] Store subscription and confirmation timestamps.
- [ ] Add unique email constraint.
- [ ] Add double opt-in confirmation.
- [ ] Generate secure confirmation tokens.
- [ ] Implement confirmation endpoint.
- [ ] Implement unsubscribe endpoint.
- [ ] Prevent duplicate subscriptions.
- [ ] Handle expired and invalid tokens.

### 4. Subscription Frontend

- [ ] Add newsletter subscription form to the website.
- [ ] Add email validation.
- [ ] Add English and Persian labels.
- [ ] Add privacy/consent notice.
- [ ] Show successful subscription message.
- [ ] Show confirmation-pending message.
- [ ] Show invalid or duplicate subscription messages.
- [ ] Make the form responsive.

### 5. Email System

- [ ] Configure production email provider.
- [ ] Configure SMTP or transactional email service.
- [ ] Create subscription confirmation email.
- [ ] Create welcome email.
- [ ] Create newsletter email template.
- [ ] Create unsubscribe confirmation email.
- [ ] Support English and Persian email content.
- [ ] Configure sender name and email address.

### 6. Newsletter Campaigns

- [ ] Create newsletter campaign model.
- [ ] Allow administrators to select published news.
- [ ] Generate newsletter content from selected articles.
- [ ] Preview email before sending.
- [ ] Send to confirmed subscribers only.
- [ ] Track campaign status.
- [ ] Record delivery attempts and failures.
- [ ] Prevent accidental duplicate sends.
- [ ] Provide basic campaign statistics where supported.

### 7. Wagtail Admin

- [ ] Manage subscribers.
- [ ] Filter confirmed and unconfirmed subscribers.
- [ ] Search subscribers by email.
- [ ] View subscription dates.
- [ ] View unsubscribe status.
- [ ] Manage newsletter campaigns.
- [ ] Configure sending permissions.
- [ ] Require confirmation before sending campaigns.

### 8. News Frontend

- [ ] Create news archive.
- [ ] Create article detail page.
- [ ] Create featured article section.
- [ ] Add category filtering.
- [ ] Add pagination.
- [ ] Add related articles.
- [ ] Add responsive layouts.

### 9. SEO and Sharing

- [ ] Configure article metadata.
- [ ] Add Open Graph metadata.
- [ ] Add canonical URLs.
- [ ] Add Article structured data.
- [ ] Add social sharing links.

### 10. Security and Privacy

- [ ] Validate email addresses.
- [ ] Normalize email addresses.
- [ ] Protect subscription endpoints against abuse.
- [ ] Add rate limiting.
- [ ] Use secure, single-use confirmation tokens.
- [ ] Implement unsubscribe without requiring login.
- [ ] Avoid exposing subscriber email addresses.
- [ ] Store consent timestamp and source.
- [ ] Protect campaign sending permissions.
- [ ] Follow applicable email marketing and privacy requirements.

### 11. Testing

- [ ] Test subscription.
- [ ] Test email confirmation.
- [ ] Test duplicate subscriptions.
- [ ] Test invalid and expired tokens.
- [ ] Test unsubscribe.
- [ ] Test campaign creation.
- [ ] Test campaign sending.
- [ ] Test English and Persian emails.
- [ ] Test permissions.
- [ ] Test responsive layouts.

## Acceptance Criteria

- Visitors can subscribe using an email address.
- Subscribers must confirm their email before receiving newsletters.
- Administrators can manage subscribers.
- Administrators can create and send newsletters.
- Published news can be included in newsletters.
- Subscribers can unsubscribe at any time.
- Only confirmed, active subscribers receive campaigns.
- English and Persian are supported.
- Email sending failures are recorded.
- The system prevents accidental duplicate campaign sends.

## Estimated Time

18–28 focused development hours.

## Commit

`feat: add bilingual news and newsletter system`