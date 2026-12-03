/**
 * CRED Lifecycle Retention Analytics — Google Apps Script
 * Creates an 8-slide editable Google Slides portfolio presentation.
 * Synthetic scenario only; not CRED internal data.
 */
function createCredAnalyticsDeck() {
  const deck = SlidesApp.create('CRED Marketing & Lifecycle Retention Analytics');
  const slides = deck.getSlides();
  const W = 720, H = 405;

  const data = [
    ['CRED Lifecycle Retention Analytics',
     'RFM segmentation • 60-day cohort retention • A/B sizing • CM2 economics',
     'Adarsh Kumar | Growth & Product Analytics Portfolio'],
    ['Business Problem & Objective',
     'Challenge: post-onboarding inactivity and reward fatigue among bill-pay users.\nObjective: use lifecycle segmentation to improve repeat bill-pay behaviour while protecting contribution margin.',
     'Scenario scope: 100,000 synthetic users | seed = 42'],
    ['RFM Segmentation',
     'Champions — protect value with recognition, partner access and streaks.\nLoyalists — autopay nudges and multi-bill reminders.\nPotential Loyalists — second-bill habit loop.\nAt-Risk High Value — Day-35 win-back with capped incentive.\nHibernating — low-cost push/email; avoid heavy subsidy.',
     'RFM = Recency, Frequency and Monetary bill value'],
    ['Lifecycle Intervention Playbook',
     'Champions: zero/low-cashback benefits.\nLoyalists: autopay and bill reminders.\nPotential Loyalists: prompt second successful bill payment.\nAt-Risk High Value: time-bound ₹75–₹150 capped cashback.\nHibernating: low-cost reactivation only.',
     'Interventions are hypotheses to test, not proven causal effects.'],
    ['60-Day Retention Scenario',
     'Control: D15 66.0% | D30 49.5% | D45 41.2% | D60 37.1%.\nTreatment: D15 68.5% | D30 54.2% | D45 46.8% | D60 41.9%.\nD60 difference: +4.8 percentage points.',
     'Illustrative retention curve supplied in the project dashboard.'],
    ['A/B Experiment Design',
     'Primary metric: 60-day repeat bill-pay retention.\nTarget sample: 17,500 users per arm; 80% power; α = 0.05; target MDE +2.5 pp.\nObserved eligible segment: ~15,900 per arm; reported MDE ~2.62 pp.\nGuardrails: redemption liability <26.5% of gross CM2; P95 opt-out <1.2%.',
     'Sizing requires baseline rate and assumptions to be independently reproduced.'],
    ['Incremental CM2 & ROI',
     'Incremental orders: 80,005\nGross incremental CM2: ₹60,00,375\nCRM, wallet and messaging cost: ₹15,76,500\nNet incremental CM2: ₹44,23,875\nNet campaign ROI: 280.5%',
     'Synthetic scenario outputs. Net ROI = net incremental CM2 / campaign spend.'],
    ['Recommendations & Caveats',
     '1. Run randomized segment-level tests.\n2. Track incremental repeat bill-pay, not just clicks or redemptions.\n3. Monitor CM2 after reward and messaging costs.\n4. Scale only where lift is statistically credible and guardrails hold.',
     'Independent synthetic portfolio case study; not affiliated with CRED and not based on confidential company data.']
  ];

  // Remove the default first slide and rebuild all eight consistently.
  slides[0].remove();
  data.forEach((item, i) => {
    const slide = deck.appendSlide(SlidesApp.PredefinedLayout.BLANK);
    slide.getBackground().setSolidFill('#0D0F12');
    const title = slide.insertTextBox(item[0], 34, 28, W - 68, 56);
    title.getText().getTextStyle().setFontFamily('Arial').setFontSize(i === 0 ? 27 : 23)
      .setBold(true).setForegroundColor('#E5B869');
    const body = slide.insertTextBox(item[1], 38, 112, W - 76, 220);
    body.getText().getTextStyle().setFontFamily('Arial').setFontSize(i === 0 ? 19 : 15)
      .setForegroundColor('#F3F4F6');
    const foot = slide.insertTextBox(item[2], 38, 360, W - 76, 24);
    foot.getText().getTextStyle().setFontFamily('Arial').setFontSize(9)
      .setForegroundColor('#9CA3AF');
  });
  Logger.log('Presentation created: ' + deck.getUrl());
  return deck.getUrl();
}
