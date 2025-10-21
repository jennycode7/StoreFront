if (navigator.geolocation) {
  navigator.geolocation.getCurrentPosition(
    function (pos) {
      const lat = pos.coords.latitude;
      const lng = pos.coords.longitude;

      console.log("Your location:", lat, lng);

      // Send location to Django API
      fetch("/api/users/location/", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "X-CSRFToken": getCSRFToken(), // for Django CSRF
        },
        body: JSON.stringify({
          latitude: lat,
          longitude: lng,
        }),
      })
        .then((res) => res.json())
        .then((data) => {
          console.log("Response from server:", data);
        })
        .catch((err) => {
          console.error("Error sending location:", err);
        });
    },
    function (error) {
      console.error("Error getting location:", error.message);
    }
  );
} else {
  console.log("Geolocation is not supported by this browser.");
}

