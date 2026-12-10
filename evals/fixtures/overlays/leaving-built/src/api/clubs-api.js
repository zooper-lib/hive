import { DomainError } from '../errors.js';

const STATUS = {
  forbidden: 403,
  club_not_found: 404,
  request_not_found: 404,
  invalid_state: 409,
  already_member: 409,
  sole_owner: 409,
};

function handler(action) {
  return (request) => {
    try {
      return { status: 200, body: action(request) ?? null };
    } catch (error) {
      if (!(error instanceof DomainError)) throw error;
      return { status: STATUS[error.code] ?? 400, body: { error: error.code } };
    }
  };
}

// A request is { userId, params, body }.
export function createClubsApi({ lifecycle, membership }) {
  return {
    archiveClub: handler(({ userId, params }) => lifecycle.archive(params.clubId, userId)),
    deleteClub: handler(({ userId, params }) => lifecycle.delete(params.clubId, userId)),
    leaveClub: handler(({ userId, params }) => membership.leave(params.clubId, userId)),
    requestToJoin: handler(({ userId, params }) => membership.requestToJoin(params.clubId, userId)),
    approveJoinRequest: handler(({ userId, params }) =>
      membership.approve(params.clubId, params.requestId, userId),
    ),
  };
}
