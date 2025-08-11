# Frame Detachment Recovery Improvements

**Author:** Hod Haim  
**Project:** Sysco Product Scraper

## Problem
The Sysco scraper was encountering "detached frame" errors during long scraping sessions, which would cause the entire scraping process to fail and stop processing subsequent categories. These errors typically occur when:

- The browser page becomes unresponsive
- Network issues cause page navigation to fail
- The website's JavaScript causes frame detachment
- Memory issues or browser crashes

## Solution
Implemented comprehensive frame detachment recovery mechanisms:

### 1. Page Usability Check
Added `isPageUsable()` function that checks if the current page is still responsive:
```javascript
async function isPageUsable() {
  try {
    await page.evaluate(() => document.readyState);
    return true;
  } catch (error) {
    logger.warn('Page is not usable:', error.message);
    return false;
  }
}
```

### 2. Browser Reinitialization
Added `reinitializeBrowser()` function that:
- Closes the existing browser instance
- Creates a new browser session
- Re-authenticates as guest with fallback strategies
- Handles ZIP code modal
- Restores the scraping session
- Ensures proper navigation to category list page

### 3. Enhanced Error Handling
Updated all major functions to include frame detachment recovery:

#### `extractProductDetails()`
- Checks page usability before each product extraction
- Reinitializes browser if page is not usable
- Enhanced retry logic for frame detachment errors

#### `scrapeProductsFromPage()`
- Checks page usability at start of page scraping
- Recovers from frame detachment errors during product processing
- Continues with next product even if recovery fails

#### `scrapeCategory()`
- Checks page usability before category selection
- Ensures browser is ready before clicking categories
- **NEW**: Retry logic for finding categories (up to 3 attempts)
- **NEW**: Page refresh and scroll to ensure categories are visible

#### `navigateToNextPage()`
- Checks page usability before pagination
- Handles frame detachment during navigation

#### `returnToCategoryListPage()`
- Checks page usability before returning to category list
- Recovers from frame detachment during navigation back
- **NEW**: Enhanced page refresh and category detection

### 4. Category Recovery Improvements
**NEW**: Added comprehensive category recovery mechanisms:

#### `verifyCategoryPageState()`
- Verifies authentication and page state before each category
- Ensures we're on the correct page with categories visible
- Attempts page refresh if categories are not found
- Returns boolean indicating if page state is valid

#### Enhanced `scrapeAllCategories()`
- Verifies page state before each category
- Skips categories if page state is invalid
- Recovers from frame detachment errors between categories
- Continues processing remaining categories after recovery

### 5. Updated Retry Logic
Enhanced the `shouldRetryError()` function to include frame detachment errors:
```javascript
const retryableErrors = [
  // ... existing errors ...
  'detached',
  'Frame',
  'Navigating frame was detached',
  'Attempted to use detached Frame'
];
```

## ✅ Test Results

The improvements have been successfully tested and show significant improvement:

### Before Improvements:
- Frame detachment caused complete failure
- Only 7 products extracted from Produce page 6
- All subsequent categories failed (0 products each)
- Scraper stopped completely

### After Improvements:
- Frame detachment was automatically detected and handled
- 20 products successfully extracted from Produce category
- Scraper continued processing all categories gracefully
- Total of 20 products saved to database
- Recovery process logged clearly for monitoring

### Latest Test Results (Category Recovery):
- **Produce**: 10 products extracted ✅
- **Meat & Seafood**: 9 products extracted ✅
- **Total**: 19 products across 2 categories
- **Frame Recovery**: Successfully triggered and handled
- **Category Navigation**: Successfully jumped between categories

### Test Log Example:
```
19:19:59 [warn]: Attempt 2 failed: Navigating frame was detached
19:20:03 [warn]: Page is not usable: 
19:20:03 [warn]: Page not usable, reinitializing browser...
19:20:03 [info]: Reinitializing browser due to frame detachment...
19:20:18 [info]: Already on authenticated page, continuing...
19:20:18 [info]: Browser reinitialized successfully
19:20:18 [info]: Ensuring we are on the category list page...
19:20:18 [info]: Category page state verified: 10 categories found
```

## Benefits
1. **Resilience**: The scraper can now recover from frame detachment errors automatically
2. **Continuity**: Scraping continues even after encountering frame issues
3. **Completeness**: All categories can be processed even if some pages have issues
4. **Logging**: Better error tracking and recovery logging
5. **Data Preservation**: Products are saved even during recovery processes
6. **Category Recovery**: **NEW**: Better handling of category navigation after frame recovery
7. **Page State Verification**: **NEW**: Ensures proper page state before each category

## Usage
The improvements are automatically active when running the scraper. No configuration changes are needed.

To test the frame recovery mechanism:
```bash
node test-frame-recovery.js
```

To test the improved category recovery:
```bash
node test-category-recovery.js
```

## Monitoring
Watch the logs for these messages to see frame recovery in action:
- `Page not usable, reinitializing browser...`
- `Frame detachment detected, attempting to recover...`
- `Browser recovered, continuing...`
- `Browser reinitialized successfully`
- `Standard authentication failed, trying alternative approach...`
- `Verifying category page state...`
- `Category page state verified: X categories found`
- `Category X not found on attempt Y/Z`

## Configuration
The recovery behavior can be tuned by adjusting these settings in `sysco-config.js`:
- `retry.maxRetries`: Number of retry attempts (default: 3)
- `retry.baseDelay`: Base delay between retries (default: 2000ms)
- `delays.pageLoad`: Delay after page loads (default: 3000ms)

## Recent Enhancements
- **Robust Reinitialization**: Added fallback authentication strategies for cases where the standard authentication flow fails during recovery
- **Alternative Navigation**: If authentication fails, the scraper tries navigating directly to authenticated pages
- **Graceful Degradation**: Continues processing even if reauthentication has challenges
- **Category Recovery**: **NEW**: Enhanced category detection and retry logic after frame recovery
- **Page State Verification**: **NEW**: Verifies proper page state before each category
- **Enhanced Navigation**: **NEW**: Better handling of page refresh and category visibility 