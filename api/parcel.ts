import api from "./api";

export const getParcel = async (id: string) => {
  const res = await api.get(`/parcels/${id}`);
  return res.data;
};
