const { test, expect } = require('@playwright/test');

test.describe('Job Search', () => {
  test('search for jobs on LinkedIn', async ({ page }) => {
    await page.goto('https://www.linkedin.com/jobs/search/?keywords=software+engineer&location=United+States');
    await expect(page).toHaveTitle(/LinkedIn/);
  });

  test('search for jobs on Indeed', async ({ page }) => {
    await page.goto('https://www.indeed.com/jobs?q=software+engineer&l=United+States');
    await expect(page).toHaveTitle(/Indeed/);
  });
});
