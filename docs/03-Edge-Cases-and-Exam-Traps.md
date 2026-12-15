# DHS Trusted Tester v5.1.3 - Edge Cases & Exam Traps

Avoid these common pitfalls that frequently cause test-takers to fail exam questions.

## 1. Test 19.A (Multiple Ways) - Single Page vs Set of Pages
* **Trap:** Selecting Pass or Fail for a standalone exam web page.
* **Rule:** If the page is evaluated as a standalone test page or a step in a process, WCAG SC 2.4.5 **DOES NOT APPLY (DNA)**. Do not mark Pass or Fail!

## 2. Test 20.A (Parsing) - Missing Tool Protocol
* **Trap:** Trying to manually evaluate HTML code syntax for parsing errors.
* **Rule:** Test 20.A must be recorded directly as **NOT TESTED** because no official automated testing tool is integrated into TT v5.1.3 for this check.

## 3. Test 7.E (Images of Text) - Logotypes & Logos
* **Trap:** Marking "Does Not Apply" when a brand logo image is present.
* **Rule:** Logotypes are images of text. However, because logos cannot be replaced with plain text without breaking branding, they **PASS** Test 7.E ("The image of text cannot be replaced by text or is customizable").

## 4. Test 4.C (Keyboard Trap) vs Dialog Modals
* **Trap:** Flagging a modal dialog box as a keyboard trap because focus stays inside it.
* **Rule:** If keyboard focus is intentionally constrained inside an active modal dialog until closed, and can be exited using standard keyboard controls (e.g., `Esc` or a `Close` button), it is **NOT** a keyboard trap.

## 5. Test 5.B (Label Descriptiveness) - Purpose vs Format
* **Trap:** Confusing programmatic association with visual label descriptiveness.
* **Rule:** Test 5.B checks whether the *visual text label* adequately describes the field's purpose or required format. If a visual label reads "Input" or lacks required date formats (e.g., "MM/DD/YYYY"), it is a **FAIL**, even if programmatically linked!

## 6. Test 7.C (Background Images) - Decorative vs Essential
* **Trap:** Marking Fail whenever a background image is present.
* **Rule:** Background images pass Test 7.C as long as they are decorative or their essential information is available elsewhere in accessible text.
