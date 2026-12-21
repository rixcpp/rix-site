---
title: PDF: Resource ownership
description: Keep PDF pages and borrowed images valid throughout serialization.
route: /libraries/pdf/docs/resource-ownership/
---
# Resource ownership {#resource-ownership}

`Document` owns its pages and metadata. A reference returned from `add_page` or `page` is valid only while the underlying page vector retains its storage. Adding pages may reallocate the vector. Obtain a fresh reference by index after mutations.

`Image` owns JPEG bytes. `Page::image` and `image_fit` store pointers to the supplied image object, not copies of its bytes. The image must outlive serialization and remain at a stable address. Moving an image after placement is unsafe even if its byte buffer survives the move.

`Table` owns rows and style. `Page::table` records drawing commands at invocation; the table itself is not retained by the page. `PdfModule::write` and `save` take a const reference to a document for the duration of the call. Do not mutate the document or borrowed images concurrently with serialization.

The library uses C++ values and standard containers. No general thread-safety or concurrent mutation contract is published for document objects. Give each independent generation operation its own objects or synchronize shared access.
