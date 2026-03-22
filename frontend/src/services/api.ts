import axios from "axios";
import type { Aluno } from "@/types";

const http = axios.create({
  baseURL: "/api",
  headers: { "Content-Type": "application/json" },
});

// --- Alunos CRUD ---

export async function getAlunos(): Promise<Aluno[]> {
  const { data } = await http.get<Aluno[]>("/alunos/");
  return data;
}

export async function getAluno(id: number): Promise<Aluno> {
  const { data } = await http.get<Aluno>(`/alunos/${id}`);
  return data;
}

export async function createAluno(payload: Record<string, unknown>): Promise<Aluno> {
  const { data } = await http.post<Aluno>("/alunos/", payload);
  return data;
}

export async function updateAluno(
  id: number,
  payload: Record<string, unknown>
): Promise<Aluno> {
  const { data } = await http.patch<Aluno>(`/alunos/${id}`, payload);
  return data;
}

export async function deleteAluno(id: number): Promise<void> {
  await http.delete(`/alunos/${id}`);
}
