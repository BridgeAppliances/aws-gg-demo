let baseURL;

if (import.meta.env.PROD) {
  baseURL = 'http://localhost:8080';
}

console.log(baseURL);
console.log(import.meta.env.MODE);
console.log(import.meta.env.PROD);
console.log(import.meta.env.DEV);

export const get = async (endpoint) => {
  if (!baseURL) {
    return;
  }
  const fetchResponse = await fetch(`${baseURL}/${endpoint}`, {
    method: 'GET',
    //   headers: {
    //     'Content-Type': 'application/json',
    //   },
    credentials: 'same-origin',
  });

  if (fetchResponse.ok) {
    const textResponse = await fetchResponse.clone().text();
    if (textResponse) {
      return await fetchResponse.json();
    }
  }
};
// export const put = async (endpoint) => {
//   if (!baseURL) {
//     return;
//   }
//   const fetchResponse = await fetch(`${baseURL}/${endpoint}`, {
//     method: 'PUT',
//     //   headers: {
//     //     'Content-Type': 'application/json',
//     //   },
//     credentials: 'same-origin',
//   });

//   if (fetchResponse.ok) {
//     const textResponse = await fetchResponse.clone().text();
//     if (textResponse) {
//       return await fetchResponse.json();
//     }
//   }
// };

// export const post = async (endpoint) => {
//   if (!baseURL) {
//     return;
//   }
//   try {
//     const fetchResponse = await fetch(`${baseURL}/${endpoint}`, {
//       method: 'POST',
//       //   headers: {
//       //     'Content-Type': 'application/json',
//       //   },
//       credentials: 'same-origin',
//     });

//     if (fetchResponse.ok) {
//       const textResponse = await fetchResponse.clone().text();
//       if (textResponse) {
//         return await fetchResponse.json();
//       }
//     }
//   } catch (e) {
//     console.log(e);
//   }
// };
