# HTML inputs

## Placing the caret in an email field throws

- **`setSelectionRange` on an `<input type="email">` throws** `InvalidStateError: The input
  element's type ('email') does not support selection` (seen in Chromium, through Storybook
  tests): the HTML spec gives no selection API to `email` (nor `number`, `date`…) inputs. Typical
  case: a field pre-filled with a default domain (`@example.com`) where the caret should start
  before it.
- Use `type="text"` with `inputMode="email"` and `autoComplete="email"`: the same mobile keyboard
  and autofill, and the selection API works. Validate the address with a pattern, as the browser no
  longer does.
- The caret set on `focus` is moved again by the click that focused the field: set it on `focus`
  (keyboard) **and** on `click` (pointer).
