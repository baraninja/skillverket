// SPDX-License-Identifier: Apache-2.0
// Omdirigerar www.skillverket.se till skillverket.se med 301 och behåller sökväg och query.
export default {
  fetch(request) {
    const url = new URL(request.url);
    url.hostname = "skillverket.se";
    url.protocol = "https:";
    url.port = "";
    return Response.redirect(url.toString(), 301);
  },
};
