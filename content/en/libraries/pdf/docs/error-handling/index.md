---
title: PDF: Errors and results
description: Handle PDF library results, statuses, exceptions and file failures.
route: /libraries/pdf/docs/error-handling/
---
# Errors and results {#errors-and-results}

Expected failures use [`PdfResult<T>`](/libraries/pdf/reference/types/pdfresult/), [`PdfStatus`](/libraries/pdf/reference/types/pdfstatus/) and [`PdfError`](/libraries/pdf/reference/types/pdferror/). Check `ok()` or `failed()` before reading a result value. `PdfError::code()` returns a [`PdfErrorCode`](/libraries/pdf/reference/types/pdferrorcode/); `message()` supplies context.

```cpp
auto result = rix::pdf::Image::load_jpeg("input.jpg");
if (result.failed())
{
    std::cerr << result.error().message() << '\n';
    return 1;
}
```

The result model covers expected library errors such as invalid data or file operations. It is not a universal no-throw contract. Allocation failures and standard C++ exceptions can still propagate. The separate legacy `<rix/pdf/pdf.hpp>` surface includes exception-based paths; it is not included by `<rix/pdf.hpp>`.

Do not infer that successful `write` implies file output or that successful `save` implies a durable, atomic update. Preserve the error code and message when reporting a failure.
