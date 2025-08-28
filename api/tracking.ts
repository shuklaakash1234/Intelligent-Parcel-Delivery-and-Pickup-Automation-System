import api from "./api";

export const pushTracking = async (parcelId: string, event: string, location: any) => {
  const data = {
    parcel_id: parcelId,
    timestamp: Math.floor(Date.now() / 1000),
    location,
    event,
  };
  const res = await api.post("/tracking/push", data);
  return res.data;
};
